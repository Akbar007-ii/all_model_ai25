from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path




diabetes_router = APIRouter(prefix='/diabetes',tags=['Diabetes'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'diabetes_model.pkl'
path_scaler = BASE_DIR / 'ml_models' / 'diabetes_scaler.pkl'

model = joblib.load(path_model)
scaler = joblib.load(path_scaler)


class DiabetesData(BaseModel):
    Pregnancies: int
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


@diabetes_router.post('/predict_diabetes', response_model=dict)
async def predict_diabetes(data: DiabetesData):
    new_data = data.dict()
    features = list(new_data.values())
    scaled_data = scaler.transform([features])
    predict = int(model.predict(scaled_data)[0])
    return {'prediction': predict}