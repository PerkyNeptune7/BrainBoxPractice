from fastapi import FastAPI


app = FastAPI()
@app.get("/zond/{zone_id}/status")
def read_item(zone_id: int, detailed: bool):
    temp = 22.0
    humidity = 45.0
    status = "Optimal"
    if detailed:
        return {"zone_id": zone_id, "temp": temp, "humidity": humidity, "status": status}
    else: 
        return {"zone_id": zone_id, "status": status}