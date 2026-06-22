from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path




house_price_router = APIRouter(prefix='/house_price',tags=['House Price'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'sale_price_model1.pkl'
path_scaler = BASE_DIR / 'ml_models' / 'sale_price_scaler1.pkl'

model = joblib.load(path_model)
scaler = joblib.load(path_scaler)


class DataHouse(BaseModel):
    GrLivArea: int
    YearBuilt: int
    GarageCars: int
    TotalBsmtSF: int
    FullBath:int
    OverallQual: int
    Neighborhood: str

@house_price_router.post('/predict', response_model=dict)
async def predict_price(data: DataHouse):
    new_data = data.dict()
    new_neighborhood = new_data.pop('Neighborhood')
    neighborhood_0_1 = [
        1 if new_neighborhood == 'Blueste' else 0,
        1 if new_neighborhood == 'BrDale' else 0,
        1 if new_neighborhood == 'BrkSide' else 0,
        1 if new_neighborhood == 'ClearCr' else 0,
        1 if new_neighborhood == 'CollgCr' else 0,
        1 if new_neighborhood == 'Crawfor' else 0,
        1 if new_neighborhood == 'Edwards' else 0,
        1 if new_neighborhood == 'Gilbert' else 0,
        1 if new_neighborhood == 'IDOTRR' else 0,
        1 if new_neighborhood == 'MeadowV' else 0,
        1 if new_neighborhood == '_Mitchel' else 0,
        1 if new_neighborhood == 'NAmes' else 0,
        1 if new_neighborhood == 'NPkVill' else 0,
        1 if new_neighborhood == 'NWAmes' else 0,
        1 if new_neighborhood == 'NoRidge' else 0,
        1 if new_neighborhood == 'NridgHt' else 0,
        1 if new_neighborhood == 'OldTown' else 0,
        1 if new_neighborhood == 'SWISU' else 0,
        1 if new_neighborhood == 'Sawyer' else 0,
        1 if new_neighborhood == 'SawyerW' else 0,
        1 if new_neighborhood == 'Somerst' else 0,
        1 if new_neighborhood == 'StoneBr' else 0,
        1 if new_neighborhood == 'Timber' else 0,
        1 if new_neighborhood == 'Veenker' else 0,
    ]

    features = list(new_data.values()) + neighborhood_0_1
    scaler_features = scaler.transform([features])
    predict = model.predict(scaler_features)[0]
    return {'predict price': predict}