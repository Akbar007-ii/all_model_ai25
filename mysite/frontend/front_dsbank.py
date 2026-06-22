import streamlit as st
import requests

def ds_bank():
    st.title('Predict DsBank')



    person_age = st.number_input(label='person_age',min_value=0,max_value=100)
    person_income = st.number_input(label='person_income')
    person_emp_exp = st.number_input(label='person_emp_exp',min_value=0,max_value=60)
    loan_amnt = st.number_input(label='loan_amnt')
    loan_int_rate =st.number_input(label='loan_int_rate', min_value=0,max_value=30)
    credit_score = st.number_input(label='credit_score',min_value=0,max_value=1000)
    person_home_ownership = st.selectbox('person_home_ownership:',['RENT','OWN','OTHER'])

    dsbank_data = {
        "person_age": person_age,
        "person_income": person_income,
        "person_emp_exp": person_emp_exp,
        "loan_amnt": loan_amnt,
        "loan_int_rate": loan_int_rate,
        "credit_score": credit_score,
        "person_home_ownership": person_home_ownership,

    }

    url_backend = 'http://127.0.0.1:8001/dsbank/predict'

    if st.button('Check'):
        answer = requests.post(url_backend,json=dsbank_data)
        if answer.status_code == 200:
            st.write(answer.text)
        else:
            st.error('error with backend')