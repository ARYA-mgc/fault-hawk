import os
import sys
import numpy as np
import tensorflow as tf

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import MODEL_DIR, LSTM_MODEL_PATH, ISOLATION_FOREST_PATH
from ai_engine.lstm_autoencoder import build_lstm_autoencoder
from ai_engine.isolation_forest import PointAnomalyDetector

def train_pipeline():
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)

    print("[TRAINING] Generating dummy training data...")
    # Generate (samples, timesteps, features)
    samples = 500
    timesteps = 1
    features = 64 + 5 # 64 FFT bins + 5 low freq sensors
    
    X_train = np.random.normal(0, 0.1, (samples, timesteps, features))
    
    print("[TRAINING] Building and fitting LSTM Autoencoder...")
    lstm = build_lstm_autoencoder(timesteps, features)
    lstm.fit(X_train, X_train, epochs=5, batch_size=32, verbose=0)
    
    print(f"[TRAINING] Exporting to TFLite: {LSTM_MODEL_PATH}")
    converter = tf.lite.TFLiteConverter.from_keras_model(lstm)
    converter.target_spec.supported_ops = [
        tf.lite.OpsSet.TFLITE_BUILTINS,
        tf.lite.OpsSet.SELECT_TF_OPS 
    ]
    converter._experimental_lower_tensor_list_ops = False
    try:
        tflite_model = converter.convert()
        with open(LSTM_MODEL_PATH, 'wb') as f:
            f.write(tflite_model)
    except Exception as e:
        print(f"[WARNING] TFLite conversion failed: {e}. You may need to train on a full PC.")
        
    print("[TRAINING] Fitting Isolation Forest...")
    X_flat = X_train.reshape(samples, -1)
    forest = PointAnomalyDetector(contamination=0.01)
    forest.train(X_flat)
    forest.save(ISOLATION_FOREST_PATH)
    
    print("[TRAINING] Pipeline models compiled and saved.")

if __name__ == "__main__":
    train_pipeline()
