from fastapi import FastAPI
import asyncio

app = FastAPI()

@app.post("/predict-usage/{building_id}")
async def energypredict(building_id: int):
    await asyncio.sleep(3)
    return {"building_id": building_id, "predicted_load": "200"}