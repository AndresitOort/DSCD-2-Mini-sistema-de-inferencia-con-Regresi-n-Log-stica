from pathlib import Path
import streamlit as st
import requests
import pandas as pd

this_file_adress = Path().resolve()
data_file_adress = this_file_adress.parent/'data/bank'/'bank.csv'
data = pd.read_csv(data_file_adress,sep=';')
categoricas = data[['job','marital','education']]

#Creamos un diccionario que contenga todas las categóricas.

categoricas_dicc = {}
for key in categoricas.keys():
    categoricas_dicc[key] = []
    for i in range(len(categoricas[key])):
        if categoricas[key][i] not in categoricas_dicc[key]:
            categoricas_dicc[key].append(categoricas[key][i])
            

st.title("Predicción de Depósitos Bancarios")
st.write("Ingresa los datos del cliente para evaluar su potencial de suscripción.")

# Formulario para ingresar datos
with st.form("client_form"):
    age = st.number_input("Edad", value=30)
    job = st.selectbox("Trabajo", categoricas_dicc['job'])
    marital = st.selectbox("Estado Civil", categoricas_dicc['marital'])
    education = st.selectbox("Nivel Educativo", categoricas_dicc['education'])
    balance = st.number_input("Saldo en Cuenta (Balance)", value=1000.0)
    housing = st.selectbox("¿Tiene crédito hipotecario?", ["yes", "no"])
    loan = st.selectbox("¿Tiene crédito personal?", ["yes", "no"])
    campaign = st.number_input("Contactos en esta campaña", min_value=1, value=1)
    
    submitted = st.form_submit_button("Evaluar Cliente")

# Al hacer clic en el botón
if submitted:
    # 1. Empaquetar los datos recibidos
    payload = {
        "age": age,
        "job": job,
        "marital": marital,
        "education": education,
        "balance": balance,
        "housing": housing,
        "loan": loan,
        "campaign": campaign
    }
    
    # 2. Enviar petición HTTP POST a tu API local
    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            st.success(f"Resultado: **{result['classification']}**")
            st.write(f"Probabilidad de suscripción: **{result['probability'] * 100:.1f}%**")
        elif response.status_code == 422:
            st.error("Error 422: Los datos ingresados no son válidos para el modelo (fuera de rango o tipo incorrecto).")
        else:
            st.error(f"Error en el servidor: Código {response.status_code}")
            
    except Exception as e:
        st.error(f"No se pudo conectar con la API. Asegúrate de que FastAPI esté corriendo. Error: {e}")
