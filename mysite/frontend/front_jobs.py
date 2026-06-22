import  streamlit as st
import requests


def jobs():
    st.title('Predict HREmployee')



    OverTime = st.number_input(label='OverTime')
    MonthlyIncome = st.number_input(label='MonthlyIncome')
    DistanceFromHome = st.number_input(label='DistanceFromHome')
    Age = st.number_input(label='Age',min_value=0,max_value=100)
    JobSatisfaction = st.number_input(label='JobSatisfaction')
    EnvironmentSatisfaction = st.number_input(label='EnvironmentSatisfaction')
    YearsAtCompany = st.number_input(label='YearsAtCompany')
    WorkLifeBalance = st.number_input(label='WorkLifeBalance')
    JobRole = st.selectbox('JobRole',['Human Resources','Laboratory Technician','Manager'
                        'Manufacturing Director','Research Director','Research Scientist','Sales Executive','Sales Representative'])

    HREmployee_data = {
        "OverTime": OverTime,
        "MonthlyIncome": MonthlyIncome,
        "DistanceFromHome": DistanceFromHome,
        "Age": Age,
        "JobSatisfaction": JobSatisfaction,
        "EnvironmentSatisfaction": EnvironmentSatisfaction,
        "YearsAtCompany": YearsAtCompany,
        "WorkLifeBalance": WorkLifeBalance,
        "JobRole": JobRole
    }

    url_backend = 'http://127.0.0.1:8001/predict'

    if st.button('Check'):
        answer = requests.post(url_backend,json=HREmployee_data)
        if answer.status_code == 200:
            st.write(answer.text)
        else:
            st.error('error with backend')