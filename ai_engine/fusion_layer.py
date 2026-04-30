class ScoreFusion:
    def __init__(self, lstm_weight=0.6, forest_weight=0.4):
        self.lstm_weight = lstm_weight
        self.forest_weight = forest_weight
        # Expected max loss to normalize LSTM score between 0 and 1
        self.max_expected_loss = 2.0

    def compute_final_score(self, lstm_loss, forest_score):
        # Normalize LSTM loss (0.0 to 1.0)
        norm_lstm = min(lstm_loss / self.max_expected_loss, 1.0)
        
        # Forest returns -1 for anomaly, 1 for normal. Let's map to 0 (normal) to 1 (anomaly)
        # Decision function is usually < 0 for anomaly.
        # We will use the raw forest score if available, or just map the binary output
        norm_forest = 1.0 if forest_score == -1 else 0.0
        
        final_score = (norm_lstm * self.lstm_weight) + (norm_forest * self.forest_weight)
        return final_score
