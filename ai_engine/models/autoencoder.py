import tensorflow as tf
from tensorflow.keras import layers, models

def build_autoencoder(input_dim):
    # Encoder
    encoder_input = layers.Input(shape=(input_dim,))
    x = layers.Dense(64, activation="relu")(encoder_input)
    x = layers.Dense(32, activation="relu")(x)
    encoded = layers.Dense(16, activation="relu")(x)

    # Decoder
    x = layers.Dense(32, activation="relu")(encoded)
    x = layers.Dense(64, activation="relu")(x)
    decoder_output = layers.Dense(input_dim, activation="linear")(x)

    autoencoder = models.Model(encoder_input, decoder_output)
    autoencoder.compile(optimizer="adam", loss="mse")
    
    return autoencoder
