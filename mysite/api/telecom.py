from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path



telecom_route = APIRouter(prefix='/telecom',tags=['Telecom Project'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'telecom2_model.pkl'
path_scaler = BASE_DIR / 'ml_models' / 'telecom2_scaler.pkl'

model = joblib.load(path_model)
scaler = joblib.load(path_scaler)


class TelecomSchema(BaseModel):
    tenure: int
    MonthlyCharges: float
    TotalCharges: float
    Contract: str
    InternetService: str
    OnlineSecurity: str
    TechSupport: str


@telecom_route.post('/predict',response_model=dict)
async def predict(data: TelecomSchema):
    new_data = data.dict()
    new_contract = new_data.pop('Contract')
    contract_0_1 = [
        1 if new_contract == 'One year'else 0,
        1 if new_contract == 'Two year' else 0,
    ]
    new_service = new_data.pop('InternetService')
    service_0_1 = [
        1 if new_service == 'Fiber optic' else 0,
        1 if new_service == 'No' else 0
    ]
    new_security = new_data.pop('OnlineSecurity')
    security_0_1 = [
        1 if new_security == 'No internet service' else 0,
        1 if new_security == 'Yes' else 0
    ]
    new_support = new_data.pop('TechSupport')
    support_0_1 = [
        1 if new_support == 'No internet service'else 0,
        1 if new_support == 'Yes' else 0
    ]

    features = list(new_data.values()) + contract_0_1 + service_0_1 +security_0_1+support_0_1
    scaler_data = scaler.transform([features])
    predict = model.predict(scaler_data)[0]
    return {'predict': round(predict)}