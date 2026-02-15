from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import pandas as pd

model = joblib.load("ambulance_ml_model.pkl")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class PredictionInput(BaseModel):
    distance_km: float
    traffic_level: str
    weather: str
    time_of_day: str
    day_of_week: str
    ambulance_availability: int

@app.post("/predict")
def predict(data: PredictionInput):
    df = pd.DataFrame([data.dict()])
    prediction = model.predict(df)
    return {
        "predicted_response_time": round(float(prediction[0]), 2)
    }
