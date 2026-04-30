import os

# Hardware Settings
I2C_BUS = 1
MPU6050_ADDR = 0x68
ADS1115_ADDR = 0x48
BMP280_ADDR = 0x76
INA219_ADDR = 0x40
DHT22_PIN = 4

# Recovery Hardware Pins (BCM Mode)
RELAY_1_PIN = 17 # Motor/Machine cutoff
RELAY_2_PIN = 27 # Backup system
BUZZER_PIN = 22  # Operator Alert
LED_PIN = 23     # Status indicator

# System Settings
HIGH_FREQ_SAMPLING_RATE_HZ = 1000 
FFT_WINDOW_SIZE = 1024
POLLING_RATE_MS = 10

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "ai_engine", "models")
LSTM_MODEL_PATH = os.path.join(MODEL_DIR, "lstm_autoencoder.tflite")
ISOLATION_FOREST_PATH = os.path.join(MODEL_DIR, "isolation_forest.pkl")
DB_PATH = os.path.join(BASE_DIR, "storage", "fault_history.db")

# Thresholds
WARNING_THRESHOLD = 0.4
CRITICAL_THRESHOLD = 0.7
