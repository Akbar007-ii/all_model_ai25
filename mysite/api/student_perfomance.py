from fastapi import APIRouter
from pydantic import BaseModel
import joblib
from pathlib import Path



students_route = APIRouter(prefix='/student',tags=['Student Performance'])

BASE_DIR = Path(__file__).resolve().parent.parent

path_model = BASE_DIR / 'ml_models' / 'model.pkl'
path_scaler = BASE_DIR / 'ml_models' / 'scaler.pkl'

model = joblib.load(path_model)
scaler = joblib.load(path_scaler)

class StudentDataSchema(BaseModel):
    gender: str
    reading_score: int
    writing_score: int
    race_ethnicity_group: str
    parental_level_of_education: str
    lunch: str
    test_preparation_course: str

@students_route.post('/predict',response_model=dict)
async def predict(data: StudentDataSchema):
    student_data = data.dict()

    new_gender = student_data.pop('gender')
    gender_0_1 = [
        1 if new_gender == 'male' else 0
    ]

    new_race = student_data.pop('race_ethnicity_group')
    race_0_1 = [
        1 if new_race == 'group B' else 0,
        1 if new_race == 'group C' else 0,
        1 if new_race == 'group D' else 0,
        1 if new_race == 'group E' else 0
    ]

    new_education = student_data.pop('parental_level_of_education')
    education_0_1 = [
        1 if new_education == "bachelor's degree" else 0,
        1 if new_education == 'high school' else 0,
        1 if new_education == "master's degree" else 0,
        1 if new_education == 'some college' else 0,
        1 if new_education == 'some high school' else 0
    ]

    new_lunch = student_data.pop('lunch')
    lunch_0_1 = [
        1 if new_lunch == 'standard' else 0
    ]

    new_course = student_data.pop('test_preparation_course')
    course_0_1 = [
        1 if new_course == 'none' else 0
    ]

    features = gender_0_1 + list(student_data.values()) + race_0_1 + education_0_1 + lunch_0_1 + course_0_1
    scaler_data = scaler.transform([features])
    predict = model.predict(scaler_data)[0]
    return {'predict': round(predict)}