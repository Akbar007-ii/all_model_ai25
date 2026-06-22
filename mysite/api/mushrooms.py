from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path




mushrooms_router = APIRouter(prefix='/mushrooms',tags=['Mushrooms'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'model_mushrooms.pkl'


model = joblib.load(path_model)


class MushroomsData(BaseModel):
    cap_shape:str
    cap_surface: str
    cap_color:str
    bruises:str
    odor:str
    gill_attachment:str
    gill_spacing:str
    gill_size:str
    gill_color:str
    stalk_shape:str
    stalk_root:str
    stalk_surface_above_ring:str
    stalk_surface_below_ring:str
    stalk_color_above_ring:str
    stalk_color_below_ring:str
    veil_color:str
    ring_number:str
    ring_type:str
    spore_print_color:str
    population:str
    habitat:str

labels_cap_shape = ['c','f','k','s','x']
labels_cap_surface = ['g','s','y']
labels_cap_color = ['c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y']
labels_odor = ['c', 'f', 'l', 'm', 'n','p','s','y']
labels_gill_color = ['e', 'g', 'h', 'k','n','o','p', 'r', 'u', 'w', 'y']
labels_stalk_root = ['c', 'e', 'r']
labels_stalk_surface_above_ring = ['k','s', 'y']
labels_stalk_surface_below_ring = ['k', 's', 'y']
labels_stalk_color_above_ring = ['c', 'e','g', 'n','o', 'p', 'w', 'y']
labels_stalk_color_below_ring = ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
labels_veil_color = ['o', 'w', 'y']
labels_ring_type = ['f', 'l', 'n', 'p']
labels_spore_print_color = ['h', 'k', 'n', 'o', 'p', 'u', 'w', 'y']
labels_population = ['c','n','s','v','y']
labels_habitat = ['g', 'l', 'm', 'p', 'u', 'w']


@mushrooms_router.post('/predict',response_model=dict)
async def predict(data: MushroomsData):
    new_data = data.dict()

    new_cap_shape = new_data.pop('cap_shape')
    cap_shape_0_1 = [1 if i == new_cap_shape else 0 for i in labels_cap_shape]

    new_cap_surface = new_data.pop('cap_surface')
    cap_surface_0_1 = [1 if i == new_cap_surface else 0 for i in labels_cap_surface]

    new_cap_color = new_data.pop('cap_color')
    cap_color_0_1 = [1 if i == new_cap_color else 0 for i in labels_cap_color]

    new_bruises = new_data.pop('bruises')
    bruises_0_1 = [1 if new_bruises == 't' else 0]

    new_odor = new_data.pop('odor')
    odor_0_1 = [1 if i == new_odor else 0 for i in labels_odor]

    new_gill_attachment = new_data.pop('gill_attachment')
    gill_attachment_0_1 = [1 if new_gill_attachment == 'f' else 0]

    new_gill_spacing = new_data.pop('gill_spacing')
    gill_spacing_0_1 = [1 if new_gill_spacing == 'w' else 0]

    new_gill_size = new_data.pop('gill_size')
    gill_size_0_1 = [1 if new_gill_size == 'n' else 0]

    new_gill_color = new_data.pop('gill_color')
    gill_color_0_1 = [1 if i == new_gill_color else 0 for i in labels_gill_color]

    new_stalk_shape = new_data.pop('stalk_shape')
    stalk_shape_0_1 = [1 if new_stalk_shape == 't' else 0]

    new_stalk_root = new_data.pop('stalk_root')
    stalk_root_0_1 = [1 if i == new_stalk_root else 0 for i in labels_stalk_root]

    new_stalk_surface_above_ring = new_data.pop('stalk_surface_above_ring')
    stalk_surface_above_ring_0_1 = [1 if i == new_stalk_surface_above_ring else 0 for i in labels_stalk_surface_above_ring]

    new_stalk_surface_below_ring = new_data.pop('stalk_surface_below_ring')
    stalk_surface_below_ring_0_1 = [1 if i == new_stalk_surface_below_ring else 0 for i in labels_stalk_surface_below_ring]

    new_stalk_color_above_ring = new_data.pop('stalk_color_above_ring')
    stalk_color_above_ring_0_1 = [1 if i == new_stalk_color_above_ring else 0 for i in labels_stalk_color_above_ring]

    new_stalk_color_below_ring = new_data.pop('stalk_color_below_ring')
    stalk_color_below_ring_0_1 = [1 if i == new_stalk_color_below_ring else 0 for i in labels_stalk_color_below_ring]

    new_veil_color = new_data.pop('veil_color')
    veil_color_0_1 = [1 if i == new_veil_color else 0 for i in labels_veil_color]

    new_ring_number = new_data.pop('ring_number')
    ring_number_0_1 = [1 if new_ring_number == 'o' else 0, 1 if new_ring_number == 't' else 0]

    new_ring_type = new_data.pop('ring_type')
    ring_type_0_1 = [1 if i == new_ring_type else 0 for i in labels_ring_type]

    new_spore_print_color = new_data.pop('spore_print_color')
    spore_print_color_0_1 = [1 if i == new_spore_print_color else 0 for i in labels_spore_print_color]

    new_population = new_data.pop('population')
    population_0_1 = [1 if i == new_population else 0 for i in labels_population]

    new_habitat = new_data.pop('habitat')
    habitat_0_1 = [1 if i == new_habitat else 0 for i in labels_habitat]

    features =list(cap_shape_0_1 + cap_surface_0_1 + cap_color_0_1 + bruises_0_1 + odor_0_1 + gill_attachment_0_1 + gill_spacing_0_1 + gill_size_0_1
                   + gill_color_0_1 + stalk_shape_0_1 + stalk_root_0_1+ stalk_surface_above_ring_0_1 + stalk_surface_below_ring_0_1
                   + stalk_color_above_ring_0_1 + stalk_color_below_ring_0_1 + veil_color_0_1 + ring_number_0_1 + ring_type_0_1+ spore_print_color_0_1
                   + population_0_1 + habitat_0_1)
    pred = int(model.predict([features])[0])
    return {'prediction':pred}