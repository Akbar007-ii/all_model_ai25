from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path




HREmployee1_router = APIRouter(prefix='/mushrooms',tags=['Mushrooms'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'model_HREmployee1.pkl'


model = joblib.load(path_model)

class HREmployeeData(BaseModel):
    OverTime: int
    MonthlyIncome: int
    DistanceFromHome: int
    Age: int
    JobSatisfaction: int
    EnvironmentSatisfaction: int
    YearsAtCompany: int
    WorkLifeBalance: int
    JobRole: str

@HREmployee1_router.post('/predict',response_model=dict)
async def predict_price(data: HREmployeeData):
    new_data = data.dict()
    new_JobRole = new_data.pop('JobRole')
    JobRole_0_1 = [
        1 if new_JobRole == 'Human Resources'else 0,
        1 if new_JobRole == 'Laboratory Technician' else 0,
        1 if new_JobRole == 'Manager' else 0,
        1 if new_JobRole == 'Manufacturing Director' else 0,
        1 if new_JobRole == 'Research Director' else 0,
        1 if new_JobRole == 'Research Scientist' else 0,
        1 if new_JobRole == 'Sales Executive' else 0,
        1 if new_JobRole == 'Sales Representative' else 0,

]

    features = list(new_data.values()) + JobRole_0_1
    predict = int(model.predict([features])[0])
    return {'predict price': predict}