from pydantic import BaseModel
from fastapi import FastAPI
from fastapi import HTTPException

# 1. Define the model FIRST
class TemperatureReading(BaseModel):
    sensor_id: int               
    value: float

app = FastAPI()
@app.post("/report-temp")
def read_item(reading: TemperatureReading):
    if reading.value>200.0:
        raise HTTPException(status_code=400, detail="Value too high!!")
    else: 
        return reading