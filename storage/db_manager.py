import sqlite3
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DB_PATH

class DatabaseManager:
    def __init__(self):
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS fault_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            score REAL,
            action TEXT,
            temperature REAL,
            current REAL,
            pressure REAL
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def log_fault(self, score, action, sensor_data):
        query = """
        INSERT INTO fault_history (score, action, temperature, current, pressure)
        VALUES (?, ?, ?, ?, ?)
        """
        try:
            self.conn.execute(query, (
                score, 
                action, 
                sensor_data.get('temperature_main', 0.0),
                sensor_data.get('current_draw', 0.0),
                sensor_data.get('pressure_sys', 0.0)
            ))
            self.conn.commit()
        except Exception as e:
            print(f"[DB ERROR] Failed to log fault: {e}")
