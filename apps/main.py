from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import joblib
import pandas as pd
import numpy as np
from pathlib import Path

app = FastAPI(title= 'API de Inferencia de Depósitos Bancarios')
file_adress = Path().resolve()
pipeline_adress = file_adress.parent /'models'/'pipeline_deposito_bancario.joblib'

try:
    pipeline = joblib.load(pipeline_adress)
except Exception as e:
    pipeline = None
    print(f"Error al cargar el pipeline: {e}")
    
class ClientData(BaseModel):
    age: int = Field(ge=18,le=100, description='Edad del Cliente (Edad entre 18 y 100 años)')
    job: str
    marital: str
    education: str
    balance: float = Field(ge=-1000000,le=1000000, description='Saldo del Cliente')
    housing: str
    loan: str
    campaign: int = Field(ge=1,le=50,description='Cantidad de Contactos en Campaña')
    
@app.get("/")
def home():
    return {"message": "API de Inferencia activa. Visita /docs para probar los endpoints."}
    
@app.post("/predict")
def predict(data: ClientData):
    if pipeline is None:
        raise HTTPException(status_code=500, detail="El modelo no está cargado.")

    # Convertir los datos de entrada a un DataFrame de Pandas de una sola fila
    input_data = pd.DataFrame([data.model_dump()])

    # Ejecutar la predicción (0 o 1)
    prediction_raw = pipeline.predict(input_data)[0]

    # Obtener la probabilidad de la clase positiva (clase 1 = 'yes')
    probabilities = pipeline.predict_proba(input_data)[0]
    prob_yes = float(probabilities[1])

    # Traducir los resultados para la respuesta
    if prediction_raw == 1 or prediction_raw == 'yes':
        pred_label = "yes"
        classification_label = "Potencialmente interesado"
    else:
        pred_label = "no"
        classification_label = "No interesado"

    # Construir y devolver la respuesta en formato JSON
    return {
        "prediction": pred_label,
        "probability": round(prob_yes, 2),
        "classification": classification_label
    }