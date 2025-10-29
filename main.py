from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import numpy as np

# Assume model, scaler, and feature_columns are already loaded somewhere else
# For example, these might be loaded in an __init__.py or at app startup in a script

# model = ... (LinearRegression object)
# scaler = ... (StandardScaler object)
# feature_columns = [...] (list of column names in correct order)

app = FastAPI(title="Manufacturing Output Prediction API")

class ModelInput(BaseModel):
    Injection_Temperature: float
    Injection_Pressure: float
    Cycle_Time: float
    Cooling_Time: float
    Material_Viscosity: float
    Ambient_Temperature: float
    Machine_Age: float
    Operator_Experience: float
    Maintenance_Hours: float
    Shift_Day: int = 0
    Shift_Evening: int = 0
    Shift_Night: int = 0
    Machine_Type_Type_B: int = 0
    Material_Grade_Premium: int = 0
    Material_Grade_Standard: int = 0
    Day_of_Week_Monday: int = 0
    Day_of_Week_Tuesday: int = 0
    Day_of_Week_Wednesday: int = 0
    Day_of_Week_Thursday: int = 0
    Day_of_Week_Friday: int = 0
    Day_of_Week_Saturday: int = 0
    Day_of_Week_Sunday: int = 0
    Temperature_Pressure_Ratio: float
    Total_Cycle_Time: float
    Efficiency_Score: float
    Machine_Utilization: float

@app.post('/predict')
def predict(data: ModelInput):
    input_dict = data.dict()
    input_df = pd.DataFrame([input_dict], columns=feature_columns)
    input_scaled = scaler.transform(input_df)
    pred = model.predict(input_scaled)[0]
    return {"predicted_parts_per_hour": float(pred)}
@app.get("/")
def root():
    return {"message": "Manufacturing Output Prediction API is running."}
