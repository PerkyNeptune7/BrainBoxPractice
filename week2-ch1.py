from fastapi import FastAPI
import asyncio
from pydantic import BaseModel

class UsageRequest(BaseModel):
    current_usage: float

app = FastAPI()
async def fetch_cloud_config():
    await asyncio.sleep(2)
    return {"high_threshold": 80.0, "low_threshold": 20.0}

@app.post("/check-usage")
async def check_usage(data:UsageRequest):
    usage = data.current_usage
    config = await fetch_cloud_config()
    if usage < config["high_threshold"]:
         return {"status": "Efficient"}
    elif usage == config["high_threshold"]:
         return {"status": "Normal"}
    else:
         return {"status": "Warning"}