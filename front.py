import streamlit as st
import requests

api_url = "http://127.0.0.1:8000/predict"

st.title("Прогноз зрелости авокадо")

firmness   = st.number_input('Жёсткость:', value=50.0, min_value=0.0, max_value=100.0)
hue        = st.number_input('Цветовой тон:', value=100.0, min_value=0.0, max_value=360.0)
saturation = st.number_input('Насыщенность:', value=70.0, min_value=0.0, max_value=100.0)
brightness = st.number_input('Яркость:', value=50.0, min_value=0.0, max_value=100.0)
color      = st.selectbox('Цвет кожицы:', ['black', 'dark green', 'green', 'purple'])
sound_db   = st.number_input('Акустический отклик:', value=60.0, min_value=0.0, max_value=100.0)
weight_g   = st.number_input('Масса:', value=220.0, min_value=0.0, max_value=400.0)
size_cm3   = st.number_input('Объём:', value=180.0, min_value=0.0, max_value=400.0)

avocado_data = {
    "firmness":       firmness,
    "hue":            hue,
    "saturation":     saturation,
    "brightness":     brightness,
    "color_category": color,
    "sound_db":       sound_db,
    "weight_g":       weight_g,
    "size_cm3":       size_cm3
}

if st.button('Проверка'):
    try:
        answer = requests.post(api_url, json=avocado_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Результат: {result.get("predicted_ripeness")}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')


