import paho.mqtt.client as mqtt
import json
import threading
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import MQTT_BROKER, MQTT_PORT, MQTT_TOPIC, ENABLE_CLOUD_SYNC

class CloudTelemetryPublisher:
    def __init__(self):
        self.enabled = ENABLE_CLOUD_SYNC
        self.client = mqtt.Client()
        self.connected = False
        
        if self.enabled:
            self.client.on_connect = self._on_connect
            self.client.on_disconnect = self._on_disconnect
            # Run MQTT loop in a background thread
            threading.Thread(target=self._start_connection, daemon=True).start()

    def _start_connection(self):
        try:
            print(f"Connecting to MQTT Broker at {MQTT_BROKER}...")
            self.client.connect(MQTT_BROKER, MQTT_PORT, 60)
            self.client.loop_start()
        except Exception as e:
            print(f"MQTT Connection Failed: {e}")

    def _on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            print("Connected to Cloud MQTT Broker.")
            self.connected = True
        else:
            print(f"Failed to connect to MQTT broker, return code {rc}")

    def _on_disconnect(self, client, userdata, rc):
        self.connected = False
        print("Disconnected from MQTT Broker.")

    def publish_status(self, system_status):
        if self.enabled and self.connected:
            payload = json.dumps(system_status)
            self.client.publish(MQTT_TOPIC, payload, qos=1)
