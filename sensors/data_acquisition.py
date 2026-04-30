import time
from .mpu6050 import MPU6050
from .ads1115 import ADS1115Sensor
from .bmp280 import BMP280Sensor
from .ina219 import INA219Sensor
from .dht22 import DHT22Sensor

class SensorManager:
    def __init__(self):
        print("[SENSORS] Initializing I2C & GPIO Sensors...")
        self.mpu = MPU6050()
        self.ads = ADS1115Sensor()
        self.bmp = BMP280Sensor()
        self.ina = INA219Sensor()
        self.dht = DHT22Sensor()

    def read_all(self):
        """
        Reads all low-frequency sensors (Polled at 10ms).
        """
        pressure, temp_bmp = self.bmp.read_data()
        current = self.ads.read_current()
        voltage = self.ina.read_voltage()
        humidity, temp_dht = self.dht.read_humidity_temp()
        
        return {
            "temperature_main": temp_dht if temp_dht > 0 else temp_bmp,
            "pressure_sys": pressure,
            "current_draw": current,
            "voltage_sys": voltage,
            "humidity": humidity
        }

    def read_vibration(self):
        """
        Reads the high-frequency vibration buffer from MPU6050.
        """
        return self.mpu.read_buffer()
