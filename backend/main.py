from fastapi import FastAPI
import joblib
from pathlib import Path
from backend.schemas import StudentData , PredictionResponse
import pandas as pd
from src import logger
import logging

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR /"notebook"/"models"/"student_score_best_model.pkl"

model = joblib.load(MODEL_PATH)

logging.info("Student performance model loaded successfully")

@app.get("/")
def home():
    return {"message":"SPP API is running"}

@app.get("/health")
def health_check():
    return {"status":"healthy","model_loaded":model is not None}

@app.post("/predict",response_model=PredictionResponse)
def predict(data: StudentData):
    try:
        logging.info("Prediction request received.")
        
        input_data = data.model_dump()
        input_df = pd.DataFrame([input_data])
        prediction = model.predict(input_df)[0]

        logging.info("Prediction completed successfully")

        return {"predicted_exam_score":float(prediction)}
    
    except Exception:
        logging.exception("Prediction failed")
        raise