import streamlit as st
import requests


def avocado():
    st.title('Avocado Predict')



    firmness = st.number_input(label='firmness')
    hue = st.number_input(label='hue',min_value=0,max_value=330)
    saturation = st.number_input(label='saturation',min_value=0,max_value=100)
    brightness = st.number_input(label='brightness',min_value=0,max_value=100)
    sound_db = st.number_input(label='sound_db',min_value=0,max_value=100)
    weight_g = st.number_input(label='weight_g',min_value=0,max_value=300)
    size_cm3 = st.number_input(label='size_cm3',min_value=0,max_value=300)
    color = st.selectbox('color',['dark green','green','purple'])


    avocado_data = {
        "firmness": firmness,
        "hue": hue,
        "saturation": saturation,
        "brightness": brightness,
        "sound_db": sound_db,
        "weight_g": weight_g,
        "size_cm3": size_cm3,
        "color": color
    }

    url_backend = 'http://127.0.0.1:8001/avocado/predict'

    if st.button('Check'):
        answer = requests.post(url_backend,json=avocado_data)
        if answer.status_code == 200:
            st.write(answer.text)
        else:
            st.error('error with backend')