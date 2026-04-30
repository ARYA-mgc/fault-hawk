import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import BUZZER_PIN, LED_PIN

try:
    import RPi.GPIO as GPIO
    HARDWARE_MODE = True
except ImportError:
    HARDWARE_MODE = False

class AlertManager:
    def __init__(self):
        self.hardware_mode = HARDWARE_MODE
        if self.hardware_mode:
            GPIO.setmode(GPIO.BCM)
            GPIO.setwarnings(False)
            GPIO.setup(BUZZER_PIN, GPIO.OUT)
            GPIO.setup(LED_PIN, GPIO.OUT)
            self.clear_alerts()
            
    def trigger_led(self):
        if self.hardware_mode:
            GPIO.output(LED_PIN, GPIO.HIGH)
            
    def trigger_buzzer(self):
        if self.hardware_mode:
            GPIO.output(BUZZER_PIN, GPIO.HIGH)
            
    def clear_alerts(self):
        if self.hardware_mode:
            GPIO.output(LED_PIN, GPIO.LOW)
            GPIO.output(BUZZER_PIN, GPIO.LOW)
