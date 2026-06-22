import streamlit as st
import requests

def telecom():
    st.title('Predict Telecom')


    tenure = st.number_input(label='tenure',min_value=0,max_value=100)
    MonthlyCharges = st.number_input(label='MonthlyCharges')
    TotalCharges = st.number_input(label='TotalCharges')
    Contract = st.selectbox('Contract',['One year','Two year'])
    InternetService = st.selectbox('InternetService',['Fiber optic','No'])
    OnlineSecurity = st.selectbox('OnlineSecurity',['No internet service','Yes'])
    TechSupport = st.selectbox('TechSupport',['No internet service','Yes'])

    telecom_data = {
        "tenure": tenure,
        "MonthlyCharges": MonthlyCharges,
        "TotalCharges":TotalCharges,
        "Contract": Contract,
        "InternetService": InternetService,
        "OnlineSecurity": OnlineSecurity,
        "TechSupport": TechSupport
    }

    url_backend = 'http://127.0.0.1:8001/predict'

    if st.button('Check'):
        answer = requests.post(url_backend,json=telecom_data)
        if answer.status_code == 200:
            st.write(answer.text)
        else:
            st.error('error with backend')