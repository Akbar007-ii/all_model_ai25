from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path




ds_bank_router = APIRouter(prefix='/ds_bank',tags=['DsBank'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'dsbank_model.pkl'
path_scaler = BASE_DIR / 'ml_models' / 'dsbank_scaler.pkl'

model = joblib.load(path_model)
scaler = joblib.load(path_scaler)

class DsbankCredit(BaseModel):
    person_age: int
    person_income: int
    person_emp_exp: int
    loan_amnt: int
    loan_int_rate: int
    credit_score: int
    person_home_ownership: str

home_labels = ['OTHER','OWN','RENT']

@ds_bank_router.post('/predict',response_model=dict)
async def predict(data: DsbankCredit):
    new_data = data.dict()
    new_home_ownership = new_data.pop('person_home_ownership')
    home_1_0 = [1 if i == new_home_ownership else 0 for i in home_labels]

    features = list(new_data.values()) + home_1_0
    scaled_data = scaler.transform([features])
    y_pred = int(model.predict(scaled_data)[0])
    return {'prediction': y_pred}