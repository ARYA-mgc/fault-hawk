import numpy as np

class KalmanFilter1D:
    def __init__(self, process_variance=1e-5, measurement_variance=1e-1):
        self.q = process_variance
        self.r = measurement_variance
        self.x = 0.0 # estimated value
        self.p = 1.0 # estimation error covariance
        self.k = 0.0 # kalman gain

    def update(self, measurement):
        # Prediction update
        self.p = self.p + self.q
        
        # Measurement update
        self.k = self.p / (self.p + self.r)
        self.x = self.x + self.k * (measurement - self.x)
        self.p = (1 - self.k) * self.p
        
        return self.x
