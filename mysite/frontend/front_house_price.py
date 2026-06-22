import  streamlit as st
import requests


def house_price():
    st.title('House Price Project')

    GrLivArea = st.number_input('GrLivArea')
    YearBuilt = st.number_input('YearBuilt')
    GarageCars = st.number_input('GarageCars',min_value=0,max_value=6)
    TotalBsmtSF = st.number_input('TotalBsmtSF')
    FullBath = st.number_input('FullBath',min_value=0,max_value=3)
    OverallQual = st.number_input('OverallQual',min_value=0,max_value=10)
    Neighborhood = st.selectbox('Neighborhood',['BrkSide','ClearCr','CollgCr','Crawfor','Edwards','NAmes','NPkVill','NWAmes','NoRidge','NridgHt','OldTown','SWISU','Sawyer','SawyerW','Somerst','StoneBr','Timber','Veenker',])


    price_data = {
        "GrLivArea": GrLivArea,
        "YearBuilt": YearBuilt,
        "GarageCars": GarageCars,
        "TotalBsmtSF": TotalBsmtSF,
        "FullBath": FullBath,
        "OverallQual": OverallQual,
        "Neighborhood": Neighborhood
    }


    url_backend = 'http://127.0.0.1:8001/house_price/predict'

    if st.button('Check'):
        answer = requests.post(url_backend,json=price_data)
        if answer.status_code == 200:
            st.write(answer.text)
        else:
            st.error('error with backend')