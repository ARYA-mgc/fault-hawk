import time
import numpy as np
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import MPU6050_ADDR, I2C_BUS, HIGH_FREQ_SAMPLING_RATE_HZ, FFT_WINDOW_SIZE

try:
    import smbus2
    HARDWARE_MODE = True
except ImportError:
    HARDWARE_MODE = False

class MPU6050:
    def __init__(self):
        self.hardware_mode = HARDWARE_MODE
        self.time_step = 1.0 / HIGH_FREQ_SAMPLING_RATE_HZ
        if self.hardware_mode:
            try:
                self.bus = smbus2.SMBus(I2C_BUS)
                self.bus.write_byte_data(MPU6050_ADDR, 0x6B, 0)
            except Exception as e:
                print(f"[MPU6050] Init error: {e}")
                self.hardware_mode = False
    
    def read_buffer(self):
        if self.hardware_mode:
            return self._read_hardware()
        return self._simulate()

    def _read_hardware(self):
        vibration_data = []
        for _ in range(FFT_WINDOW_SIZE):
            try:
                high = self.bus.read_byte_data(MPU6050_ADDR, 0x3F)
                low = self.bus.read_byte_data(MPU6050_ADDR, 0x40)
                val = (high << 8) | low
                if val > 32768: val -= 65536
                vibration_data.append(val / 16384.0)
            except:
                vibration_data.append(0.0)
            time.sleep(self.time_step)
        return np.array(vibration_data)

    def _simulate(self):
        t = np.linspace(0, FFT_WINDOW_SIZE * self.time_step, FFT_WINDOW_SIZE, endpoint=False)
        return np.sin(2 * np.pi * 60.0 * t) + np.random.normal(0, 0.1, FFT_WINDOW_SIZE)
