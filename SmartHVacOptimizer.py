from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal
from fastapi import HTTPException
import asyncio

app = FastAPI()

class CoolingRequest(BaseModel):
    target_temp: float = Field(ge=18.0, le=26.0)
    mode: Literal["ECO", "POWER"]

async def check_occupancy(wing_id: int):
    await asyncio.sleep(1)
    return 0

@app.post("/optimize/{wing_id}")
async def optimize_wing(wing_id:int, request:CoolingRequest):
    
    result = await check_occupancy(wing_id)
    if result == 0:
        raise HTTPException(status_code=400, detail="Optimization skipped: No occupancy")

    if request.target_temp > 18.0 and result != 0:
        return {
            "wing_id":wing_id,
            "status": "Optimizing",
            "mode": request.mode
        }

