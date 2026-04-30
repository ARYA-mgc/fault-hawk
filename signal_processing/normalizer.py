import numpy as np

class ZScoreNormalizer:
    def __init__(self):
        # These would ideally be loaded from the training set statistics
        self.mean = None
        self.std = None

    def fit(self, data_matrix):
        self.mean = np.mean(data_matrix, axis=0)
        self.std = np.std(data_matrix, axis=0)
        self.std[self.std == 0] = 1e-6 # prevent division by zero

    def transform(self, data_vector):
        if self.mean is None:
            return data_vector # fallback if not fitted
        return (data_vector - self.mean) / self.std
