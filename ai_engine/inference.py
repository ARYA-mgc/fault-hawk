import os
import sys
import numpy as np
import joblib

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import LSTM_MODEL_PATH, ISOLATION_FOREST_PATH
from ai_engine.fusion_layer import ScoreFusion

try:
    import tflite_runtime.interpreter as tflite
    TFLITE_AVAILABLE = True
except ImportError:
    TFLITE_AVAILABLE = False
    try:
        import tensorflow as tf
        TFLITE_AVAILABLE = True
        tflite = tf.lite
    except ImportError:
        pass

class RealTimeInference:
    def __init__(self):
        self.interpreter = None
        self.forest_model = None
        self.fusion = ScoreFusion()
        
        if TFLITE_AVAILABLE and os.path.exists(LSTM_MODEL_PATH):
            self.interpreter = tflite.Interpreter(model_path=LSTM_MODEL_PATH)
            self.interpreter.allocate_tensors()
            self.input_details = self.interpreter.get_input_details()
            self.output_details = self.interpreter.get_output_details()
        
        if os.path.exists(ISOLATION_FOREST_PATH):
            self.forest_model = joblib.load(ISOLATION_FOREST_PATH)

    def predict(self, feature_vector):
        """
        Runs both models and fuses the score.
        feature_vector shape: (1, timesteps, features) for LSTM
        For isolation forest we flatten it.
        """
        lstm_loss = 0.0
        forest_pred = 1 # Normal
        
        if self.interpreter is not None:
            features_reshaped = np.array(feature_vector, dtype=np.float32)
            self.interpreter.set_tensor(self.input_details[0]['index'], features_reshaped)
            self.interpreter.invoke()
            pred_reconstruction = self.interpreter.get_tensor(self.output_details[0]['index'])
            lstm_loss = np.mean(np.power(features_reshaped - pred_reconstruction, 2))
            
        if self.forest_model is not None:
            flat_features = np.array(feature_vector).reshape(1, -1)
            forest_pred = self.forest_model.predict(flat_features)[0]
            
        final_score = self.fusion.compute_final_score(lstm_loss, forest_pred)
        return final_score
