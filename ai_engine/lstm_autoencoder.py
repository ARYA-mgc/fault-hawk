import tensorflow as tf
from tensorflow.keras import layers, models

def build_lstm_autoencoder(timesteps, features):
    # Encoder
    encoder_input = layers.Input(shape=(timesteps, features))
    x = layers.LSTM(32, activation="relu", return_sequences=True)(encoder_input)
    x = layers.LSTM(16, activation="relu", return_sequences=False)(x)
    
    # Repeat vector to reconstruct sequence
    x = layers.RepeatVector(timesteps)(x)
    
    # Decoder
    x = layers.LSTM(16, activation="relu", return_sequences=True)(x)
    x = layers.LSTM(32, activation="relu", return_sequences=True)(x)
    decoder_output = layers.TimeDistributed(layers.Dense(features))(x)
    
    model = models.Model(encoder_input, decoder_output)
    model.compile(optimizer="adam", loss="mse")
    
    return model
