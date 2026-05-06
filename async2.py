from fastapi import FastAPI
import asyncio

async def getWeather():
    await asyncio.sleep(2)
    return {"temp":5.0}

async def getPrice():
    await asyncio.sleep(2)
    return {"price_per_kwh": 0.12}

app = FastAPI()

@app.get("/status-check")
async def getCombined():
    weather, price = await asyncio.gather(getWeather(), getPrice())
    return {
        "current_temp": weather,
        "energy_price": price
    }
