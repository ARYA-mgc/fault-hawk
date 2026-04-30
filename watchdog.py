import time
import os

class WatchdogPinger:
    def __init__(self):
        self.watchdog_fd = None
        try:
            self.watchdog_fd = os.open('/dev/watchdog', os.O_WRONLY)
            print("[WATCHDOG] Linux hardware watchdog enabled.")
        except Exception as e:
            print(f"[WATCHDOG] Could not open /dev/watchdog (needs sudo): {e}")

    def ping(self):
        if self.watchdog_fd is not None:
            try:
                os.write(self.watchdog_fd, b'\0')
            except Exception as e:
                print(f"[WATCHDOG] Failed to ping: {e}")

    def close(self):
        if self.watchdog_fd is not None:
            try:
                os.write(self.watchdog_fd, b'V') # Magic close to not reboot
                os.close(self.watchdog_fd)
            except:
                pass
