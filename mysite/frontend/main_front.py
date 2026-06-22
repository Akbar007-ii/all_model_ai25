import  streamlit as st
from front_student_perfomance import  student_performance
from front_titanic import titanic
from front_dsbank import ds_bank
from front_avocado import avocado
from front_mushrooms import mushrooms
from front_house_price import house_price
from front_diabetes import diabetes
from front_telecom import telecom
from front_jobs import jobs


st.title('ML all-models')

chose = st.sidebar.selectbox('Choose one Model',['StudentPerformance','Titanic','DsBank','Diabetes','Avocado','Mushrooms','Telecom',
                                         'House','HREmployee'])


if chose == 'StudentPerformance':
    student_performance()
elif chose == 'Titanic':
    titanic()
elif chose == 'DsBank':
    ds_bank()
elif chose == 'Avocado':
    avocado()
elif chose == 'Mushrooms':
    mushrooms()
elif chose == 'House':
    house_price()
elif chose == 'Diabetes':
    diabetes()
elif chose == 'Telecom':
    telecom()
elif chose == 'HREmployee':
    jobs()


