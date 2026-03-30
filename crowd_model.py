import pandas as pd
from sklearn.ensemble import RandomForestClassifier

class CrowdBrain:
    def __init__(self):
        self.model = RandomForestClassifier()
        self._train_model()

    def _train_model(self):
        data = pd.DataFrame({
            "hour": [9,10,11,12,13,14,15,16],
            "zone": [0,1,2,1,0,2,1,0],
            "crowd": ["low","medium","high","high","medium","low","medium","low"]
        })

        X = data[["hour", "zone"]]
        y = data["crowd"]

        self.model.fit(X, y)

    def predict(self, hour, zone):
        # FIXED (no warning now)
        X = pd.DataFrame([[hour, zone]], columns=["hour", "zone"])
        return self.model.predict(X)[0]