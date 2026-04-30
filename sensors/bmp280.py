import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import BMP280_ADDR

try:
    import board
    import busio
    import adafruit_bmp280
    HARDWARE_MODE = True
except ImportError:
    HARDWARE_MODE = False

class BMP280Sensor:
    def __init__(self):
        self.hardware_mode = HARDWARE_MODE
        if self.hardware_mode:
            try:
                self.i2c = busio.I2C(board.SCL, board.SDA)
                self.sensor = adafruit_bmp280.Adafruit_BMP280_I2C(self.i2c, address=BMP280_ADDR)
            except Exception as e:
                print(f"[BMP280] Init error: {e}")
                self.hardware_mode = False

    def read_data(self):
        if self.hardware_mode:
            try:
                return self.sensor.pressure, self.sensor.temperature
            except:
                return 101.3, 25.0
        return 101.3 + (__import__('random').random() - 0.5), 45.0 + (__import__('random').random() - 0.5)
