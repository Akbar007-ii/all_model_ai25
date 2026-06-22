import streamlit as st
import  requests


def student_performance():
    st.title('Prediction Student ')

    gender = st.selectbox('Gender:', ['male', 'female'])
    reading_score = st.number_input(label='reading_score', min_value=0, max_value=100)
    writing_score = st.number_input(label='writing_score', min_value=0, max_value=100)
    race_ethnicity_group = st.selectbox('Group:', ['group A', 'group B', 'group D', 'group C', 'group E'])
    parental_level_of_education = st.selectbox('Level of education:',
                                               ["master's degree", "bachelor's degree", "associate's degree",
                                                'some college', 'high school', 'some high school'])
    lunch = st.selectbox('Lunch', ['standard', 'free/reduced'])
    test_preparation_course = st.selectbox('Preparation Course', ['completed', 'none'])

    student_data = {
        "gender": gender,
        "reading_score": reading_score,
        "writing_score": writing_score,
        "race_ethnicity_group": race_ethnicity_group,
        "parental_level_of_education": parental_level_of_education,
        "lunch": lunch,
        "test_preparation_course": test_preparation_course
    }

    url_backend = 'http://127.0.0.1:8000/student/predict'

    if st.button('Check'):
        answer = requests.post(url_backend, json=student_data)
        if answer.status_code == 200:
            st.write(answer.text)
        else:
            st.error('error with backend')