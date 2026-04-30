import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import INA219_ADDR

try:
    import board
    import busio
    import adafruit_ina219
    HARDWARE_MODE = True
except ImportError:
    HARDWARE_MODE = False

class INA219Sensor:
    def __init__(self):
        self.hardware_mode = HARDWARE_MODE
        if self.hardware_mode:
            try:
                self.i2c = busio.I2C(board.SCL, board.SDA)
                self.sensor = adafruit_ina219.INA219(self.i2c, address=INA219_ADDR)
            except Exception as e:
                print(f"[INA219] Init error: {e}")
                self.hardware_mode = False

    def read_voltage(self):
        if self.hardware_mode:
            try:
                return self.sensor.bus_voltage
            except:
                return 0.0
        return 24.0 + (__import__('random').random() * 0.5 - 0.25)
