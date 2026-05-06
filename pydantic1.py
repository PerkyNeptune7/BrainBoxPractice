from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

# 1. Define the model FIRST
class WindowSensor(BaseModel):
    id: int               
    battery_level: float
    is_open: bool = True

# 2. Now the "Waiter" knows what a WindowSensor is
@app.post("/sensor-checkin")
def read_root(sensor: WindowSensor):
    # FastAPI has already validated 'sensor' by the time this line runs
    return {"status": "received", "id": sensor.id}