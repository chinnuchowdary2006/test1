class EdgeAIModel:
    def predict(self, temp, humidity, vibration):
        if 20 <= temp <= 35 and 30 <= humidity <= 70 and 0 <= vibration <= 3:
            return 1, 0.10
        else:
            return -1, 0.95

def get_trained_model():
    return EdgeAIModel()
