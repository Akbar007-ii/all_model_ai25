from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path




titanic_router = APIRouter(prefix='/titanic',tags=['Titanic'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'titanic_model.pkl'
path_scaler = BASE_DIR / 'ml_models' / 'titanic_scaler.pkl'

model = joblib.load(path_model)
scaler = joblib.load(path_scaler)



class TitanicDataSchema(BaseModel):
    pclass: int
    sex: str
    age: int
    fare: float
    embarked: str
    familySize: int

@titanic_router.post('/predict')
async def predict(data: TitanicDataSchema):
    new_data = data.model_dump()


    new_pol = new_data.pop('sex')
    pol_0_1 = [
        1 if new_pol == 'female' else 0
    ]

    new_embarked = new_data.pop('embarked')
    embarked_0_1 = [
        1 if new_embarked == 'Q' else 0,
        1 if new_embarked == 'S' else 0
    ]

    features = list(new_data.values()) + pol_0_1 + embarked_0_1
    data = scaler.transform([features])
    predict = model.predict(data)[0]
    return {'predict': int(predict)}