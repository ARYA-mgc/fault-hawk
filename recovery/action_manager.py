import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import WARNING_THRESHOLD, CRITICAL_THRESHOLD
from recovery.relay_controller import RelayController
from recovery.alert_manager import AlertManager

class ActionManager:
    def __init__(self):
        self.relay = RelayController()
        self.alert = AlertManager()

    def evaluate_score(self, final_score):
        """
        Severity Engine based on Fusion Score.
        Returns the action taken as string.
        """
        if final_score < WARNING_THRESHOLD:
            # NORMAL
            self.alert.clear_alerts()
            return "NORMAL"
            
        elif WARNING_THRESHOLD <= final_score < CRITICAL_THRESHOLD:
            # WARNING - LED Alert
            self.alert.trigger_led()
            return "WARNING_LED_ON"
            
        else:
            # CRITICAL - Cut Power, Buzz, LED
            self.alert.trigger_led()
            self.alert.trigger_buzzer()
            self.relay.cut_power_main()
            return "CRITICAL_SHUTDOWN"
