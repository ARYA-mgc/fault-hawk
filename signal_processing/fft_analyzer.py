import numpy as np
from scipy.fft import fft, fftfreq
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import HIGH_FREQ_SAMPLING_RATE_HZ, FFT_WINDOW_SIZE

class FFTAnalyzer:
    def __init__(self):
        self.time_step = 1.0 / HIGH_FREQ_SAMPLING_RATE_HZ
        self.window_size = FFT_WINDOW_SIZE

    def compute(self, vibration_signal):
        """Computes FFT and returns downsampled magnitudes."""
        yf = fft(vibration_signal)
        # xf = fftfreq(self.window_size, self.time_step)[:self.window_size//2]
        magnitudes = 2.0/self.window_size * np.abs(yf[0:self.window_size//2])
        
        # Downsample to 64 bins for AI model input
        downsampled = np.mean(magnitudes.reshape(-1, magnitudes.shape[0] // 64), axis=1)
        return downsampled
