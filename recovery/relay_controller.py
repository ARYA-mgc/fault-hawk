import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import RELAY_1_PIN, RELAY_2_PIN

try:
    import RPi.GPIO as GPIO
    HARDWARE_MODE = True
except ImportError:
    HARDWARE_MODE = False

class RelayController:
    def __init__(self):
        self.hardware_mode = HARDWARE_MODE
        if self.hardware_mode:
            GPIO.setmode(GPIO.BCM)
            GPIO.setwarnings(False)
            GPIO.setup(RELAY_1_PIN, GPIO.OUT)
            GPIO.setup(RELAY_2_PIN, GPIO.OUT)
            self.reset_all()
            
    def cut_power_main(self):
        if self.hardware_mode:
            GPIO.output(RELAY_1_PIN, GPIO.LOW)
            print("[RELAY] Main Power CUT!")
            
    def activate_backup(self):
        if self.hardware_mode:
            GPIO.output(RELAY_2_PIN, GPIO.LOW)
            print("[RELAY] Backup System ACTIVATED.")
            
    def reset_all(self):
        if self.hardware_mode:
            GPIO.output(RELAY_1_PIN, GPIO.HIGH)
            GPIO.output(RELAY_2_PIN, GPIO.HIGH)
