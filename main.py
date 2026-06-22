import uvicorn
from fastapi import FastAPI
from mysite.api import student_perfomance,titanic,dsbank,avocado,mushrooms,house_price,diabetes,telecom,jobs



all_model = FastAPI(title='ML all_models Math Score')

all_model.include_router(student_perfomance.students_route)
all_model.include_router(titanic.titanic_router)
all_model.include_router(dsbank.ds_bank_router)
all_model.include_router(avocado.avocado_router)
all_model.include_router(mushrooms.mushrooms_router)
all_model.include_router(house_price.house_price_router)
all_model.include_router(diabetes.diabetes_router)
all_model.include_router(telecom.telecom_route)
all_model.include_router(jobs.HREmployee1_router)


if __name__ == '__main__':
    uvicorn.run(all_model,host='127.0.0.1',port=8001)