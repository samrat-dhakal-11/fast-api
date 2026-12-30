import pandas as pd

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from schema.user_input import USerInput
from models.predict import model, predict_output ,MODEL_VERSION
from schema.prediction_response import PredictionResponse

    
app=FastAPI()

@app.get("/home")
def home():
    return {
        "message":"Insurance Premium Prediction API"
        }

@app.get("/health")
def health_check():
    return {
        "status": 'ok',
        "version": MODEL_VERSION,
        "model_loaded": model is not None
    }

@app.post("/predict",response_model= PredictionResponse)
def predict_premium(data: USerInput):

  user_input= {
    'bmi':data.bmi,
    'age_group':data.age_group,
    'lifestyle_risk':data.lifestyle_risk,
    'city_tier':data.city_tier,
    'income_lpa':data.income_lpa,                 
    'occupation':data.occupation,             
  }
  
  try:
      
    prediction= predict_output(user_input)
    return JSONResponse(status_code=201,content={'response': prediction})

  except Exception as e:
      
      return JSONResponse(status_code=500,content=str(e))
