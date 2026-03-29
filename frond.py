import streamlit as st
import requests
api_url = "http://127.0.0.1:8000/predict"

st.title('Analys')

gender = st.selectbox("Gender", ["Male", "Female"])
race = st.selectbox('Group', ['group A', 'group B', 'group C', 'group D',])
parental = st.selectbox('Education', ["bachelor's degree", "high school", "master's degree",
                                      "some college", "some high school", "associate's degree"])
lunch = st.selectbox('Lunch', ['standard', 'free/reduced'])
test = st.selectbox('Test', ['completed', 'none'])
math_score = st.number_input('Math score', value=0)
reading_score = st.number_input('Reading score', value=0)


student_data = {
    'gender': gender,
    'race_ethnicity': race,
    'parental': parental,
    'lunch': lunch,
    'test': test,
    'math_score': math_score,
    'reading_score': reading_score
}

if st.button('Проверка'):
    try:
        answer = requests.post(api_url, json=student_data, timeout=10)

        if answer.status_code == 200:
            result = answer.json()
            price = result.get("Writing_score", None)
            st.success(f'Результат: {result.get("Writing_score")}')
            # st.json(result)
        else:
            st.error(f'Ошибка: {answer.status_code}')

    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')