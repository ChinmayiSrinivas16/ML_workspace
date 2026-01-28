import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException

app = FastAPI()

model = joblib.load("model_pipeline.pkl")

@app.post("/predict")
def predict(data:dict):
    df = pd.DataFrame([data])
    prediction = model.predict(df)
    return {"predicted_output":int(prediction[0])}
