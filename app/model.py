import joblib
import numpy as np
import os

import mlflow

mlflow.set_tracking_uri("http://host.docker.internal:5000")

import mlflow

mlflow.set_tracking_uri("http://mlflow:5000")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, "models", "model.pkl")

model = joblib.load(model_path)

def predict(features):
    data = np.array(features).reshape(1, -1)
    prediction = model.predict(data)
    return prediction.tolist()