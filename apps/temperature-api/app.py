from fastapi import FastAPI, Query
from datetime import datetime, timezone
import random

app = FastAPI(title="temperature-api", version="1.0.0")

def sensor_id_by_location(location: str) -> str:
    if location == "Living Room":
        return "1"
    if location == "Bedroom":
        return "2"
    if location == "Kitchen":
        return "3"
    return "0"

def location_by_sensor_id(sensor_id: str) -> str:
    if sensor_id == "1":
        return "Living Room"
    if sensor_id == "2":
        return "Bedroom"
    if sensor_id == "3":
        return "Kitchen"
    return "Unknown"

def build_response(location: str, sensor_id: str) -> dict:
    return {
        "value": round(random.uniform(-28.0, 28.0), 1),
        "unit": "C",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "location": location,
        "status": "active",
        "sensor_id": sensor_id,
        "sensor_type": "TEMP",
        "description": f"Current temperature for {location}",
    }

@app.get("/temperature")
def get_temperature(location: str = Query(default="Unknown")):
    sensor_id = sensor_id_by_location(location)
    return build_response(location, sensor_id)

@app.get("/temperature/{sensorId}")
def get_temperature_by_id(sensorId: str):
    location = location_by_sensor_id(sensorId)
    return build_response(location, sensorId)