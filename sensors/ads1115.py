import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import ADS1115_ADDR

try:
    import board
    import busio
    import adafruit_ads1x15.ads1115 as ADS
    from adafruit_ads1x15.analog_in import AnalogIn
    HARDWARE_MODE = True
except ImportError:
    HARDWARE_MODE = False

class ADS1115Sensor:
    def __init__(self):
        self.hardware_mode = HARDWARE_MODE
        if self.hardware_mode:
            try:
                self.i2c = busio.I2C(board.SCL, board.SDA)
                self.ads = ADS.ADS1115(self.i2c, address=ADS1115_ADDR)
                self.chan = AnalogIn(self.ads, ADS.P0)
            except Exception as e:
                print(f"[ADS1115] Init error: {e}")
                self.hardware_mode = False

    def read_current(self):
        if self.hardware_mode:
            try:
                return self.chan.voltage
            except:
                return 0.0
        return 10.0 + (0.5 - __import__('random').random())
