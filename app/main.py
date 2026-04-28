from fastapi import FastAPI
from app.schema import InputData
from app.model import predict

app = FastAPI()   

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/predict")
def make_prediction(data: InputData):
    result = predict(data.features)
    return {"prediction": result}