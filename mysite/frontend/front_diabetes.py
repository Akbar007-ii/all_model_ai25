import streamlit as st
import requests

def diabetes():
    st.title('Predict Diabetes')

    Pregnancies = st.number_input(label='Pregnancies',min_value=0,max_value=50)
    Glucose = st.number_input(label='Glucose')
    BloodPressure = st.number_input(label='BloodPressure')
    SkinThickness = st.number_input(label='SkinThickness')
    Insulin = st.number_input(label='Insulin')
    BMI = st.number_input(label='BMI')
    DiabetesPedigreeFunction = st.number_input(label='DiabetesPedigreeFunction')
    Age = st.number_input(label='Age',min_value=0,max_value=100)

    diabetes_data = {
        "Pregnancies": Pregnancies,
        "Glucose": Glucose,
        "BloodPressure": BloodPressure,
        "SkinThickness": SkinThickness,
        "Insulin": Insulin,
        "BMI": BMI,
        "DiabetesPedigreeFunction": DiabetesPedigreeFunction,
        "Age": Age
    }





    url_backend = 'http://127.0.0.1:8001/diabetes/predict'

    if st.button('Check'):
        answer = requests.post(url_backend,json=diabetes_data)
        if answer.status_code == 200:
            st.write(answer.text)
        else:
            st.error('error with backend')