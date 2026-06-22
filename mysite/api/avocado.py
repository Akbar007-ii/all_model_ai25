from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path




avocado_router = APIRouter(prefix='/ds_avocado',tags=['Avocado'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'avocado_ripeness_dataset_model.pkl'
path_scaler = BASE_DIR / 'ml_models' / 'avocado_ripeness_dataset_scaler.pkl'

model = joblib.load(path_model)
scaler = joblib.load(path_scaler)

Ripeness = ['color_category_dark green','color_category_green','color_category_purple']

class RipenessSchema(BaseModel):
    firmness:float
    hue:int
    saturation:int
    brightness:int
    sound_db:int
    weight_g:int
    size_cm3:int
    color:str

@avocado_router.post('/predict', response_model=dict)
async def predict_avocado(data_new: RipenessSchema):
    data  = data_new.dict()

    new_color = data.pop('color')
    color_0_1 = [
        1 if new_color == 'dark green ' else 0,
        1 if new_color == 'green' else 0,
        1 if new_color == 'purple' else 0,
    ]


    features = list(data.values()) + color_0_1
    scaler_data = scaler.transform([features])
    predict = model.predict(scaler_data)[0]
    return {'predict': str(predict)}