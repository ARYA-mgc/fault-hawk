import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DHT22_PIN

try:
    import Adafruit_DHT
    HARDWARE_MODE = True
except ImportError:
    HARDWARE_MODE = False

class DHT22Sensor:
    def __init__(self):
        self.hardware_mode = HARDWARE_MODE
        
    def read_humidity_temp(self):
        if self.hardware_mode:
            try:
                humidity, temperature = Adafruit_DHT.read_retry(Adafruit_DHT.DHT22, DHT22_PIN)
                if temperature is None: temperature = 0.0
                if humidity is None: humidity = 0.0
                return humidity, temperature
            except:
                return 0.0, 0.0
        return 50.0 + (__import__('random').random()*5), 45.0 + (__import__('random').random())
