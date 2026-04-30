from sklearn.ensemble import IsolationForest
import joblib

class PointAnomalyDetector:
    def __init__(self, contamination=0.01):
        self.model = IsolationForest(n_estimators=100, contamination=contamination, random_state=42)
    
    def train(self, data):
        self.model.fit(data)
    
    def save(self, path):
        joblib.dump(self.model, path)
