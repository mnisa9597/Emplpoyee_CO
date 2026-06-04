import streamlit as st
import requests

api_url = 'http://127.0.0.1:9009/predict'


st.title('HREmployee')


time = st.selectbox('Сильно влияет на утомление и выгорание', ['Yes', 'No'])
income = st.number_input('Финансовый фактор', min_value=0)
from_home = st.number_input('Далеко ездить — чаще увольняются', min_value=0)
satisfaction = st.number_input('Удовлетворенность работой', min_value=0)
age = st.number_input('Молодые — более мобильны', min_value=0)
environment = st.number_input('Влияние среды', min_value=0)
year_company = st.number_input('Долгожители менее склонны к уходу',min_value=0)
work_balance = st.number_input('Баланс работа/жизнь важен', min_value=0)
gender = st.selectbox('Пол', ['Female', 'Male'])
travel = st.selectbox('BusinessTravel', ['Travel_Rarely', 'Travel_Frequently'])
role = st.selectbox('Некоторые роли чаще покидают', ['Human Resources' ,'Laboratory Technician' ,'Manager' ,'Manufacturing Director' ,'Research Director' ,'Research Scientist' ,'Sales Executive' ,'Sales Representative'])



employee_data = {
    'OverTime': time,
    'MonthlyIncome': income,
    'DistanceFromHome': from_home,
    'JobSatisfaction': satisfaction,
    'Age': age,
    'EnvironmentSatisfaction': environment,
    'YearsAtCompany': year_company,
    'WorkLifeBalance': work_balance,
    'Gender': gender,
    'BusinessTravel': travel,
    'JobRole': role
}


if st.button('Предсказать'):
    try:
        answer = requests.post(api_url, json=employee_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f"Result: {result.get('Predict')}")
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось соединиться с API')