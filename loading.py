import os
import asyncio
from dotenv import load_dotenv # 1. Import
from pydantic import BaseModel
from fastapi import FastAPI, Header, HTTPException

# 2. LOAD FIRST!
load_dotenv() 

app = FastAPI()

# 3. Get the key AFTER loading
api_key = os.getenv("SMART_KEY") 

class EnergyModel:
    def __init__(self, model_name: str):
        self.model_name = model_name
        print(f"--- LOADING {self.model_name} (500MB) ---") # Fixed print

    def predict(self, data: list[float]):
        return sum(data) * 1.1

# 4. Instantiate the "Singleton"
my_model = EnergyModel("Pro-Climate-AI")

class DataInput(BaseModel):
    readings: list[float]

@app.post("/secure-predict")
async def secure_predict(input_data: DataInput, x_api_key: str = Header(None)):
    if x_api_key != api_key:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    prediction = my_model.predict(input_data.readings)
    return {"model_used": my_model.model_name, "prediction": prediction}