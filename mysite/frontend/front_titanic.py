import streamlit as st
import  requests


def titanic():
    st.title('Titanic')


    pclass = st.number_input('pclass',min_value=0,max_value=100)
    sex = st.selectbox('sex',['male','female'])
    age = st.number_input('age',min_value=0,max_value=100)
    fare = st.number_input('fare',min_value=0,max_value=100)
    embarked = st.selectbox('embarked',['Embarked_Q','Embarked_S'])
    familySize = st.number_input('familySize',min_value=0,max_value=10)


    titanic_data = {
        "pclass": pclass,
        "sex": sex,
        "age": age,
        "fare": fare,
        "embarked": embarked,
        "familySize": familySize
}

    url_backend = 'http://127.0.0.1:8001/titanic/predict'

    if st.button('Check'):
        answer = requests.post(url_backend,json=titanic_data)
        if answer.status_code == 200:
            st.write(answer.text)
        else:
            st.error('error with backend')