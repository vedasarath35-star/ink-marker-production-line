from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
import os, random, time
from datetime import datetime

app = FastAPI(title="Ink Marker Production Line Backend")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

INFLUX_URL = os.getenv("INFLUX_URL", "http://localhost:8086")
INFLUX_TOKEN = os.getenv("INFLUX_TOKEN", "marker-token")
INFLUX_ORG = os.getenv("INFLUX_ORG", "srh")
INFLUX_BUCKET = os.getenv("INFLUX_BUCKET", "production")

state = {"running": False, "good_parts": 0, "defects": 0, "temperature": 25.0, "cycle_time": 0, "last_error": "None"}

def write_influx():
    try:
        client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
        write_api = client.write_api(write_options=SYNCHRONOUS)
        point = (
            Point("marker_line")
            .tag("machine", "ink_marker_01")
            .field("running", int(state["running"]))
            .field("good_parts", state["good_parts"])
            .field("defects", state["defects"])
            .field("temperature", float(state["temperature"]))
            .field("cycle_time", state["cycle_time"])
            .field("fault", 0 if state["last_error"] == "None" else 1)
        )
        write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)
        client.close()
    except Exception as exc:
        print("InfluxDB write skipped:", exc)

@app.get("/")
def home():
    return {"message": "Ink Marker Production Line Backend is running"}

@app.get("/state")
def get_state():
    return state

@app.post("/start")
def start():
    state["running"] = True
    state["last_error"] = "None"
    write_influx()
    return state

@app.post("/stop")
def stop():
    state["running"] = False
    write_influx()
    return state

@app.post("/reset")
def reset():
    state.update({"running": False, "good_parts": 0, "defects": 0, "temperature": 25.0, "cycle_time": 0, "last_error": "None"})
    write_influx()
    return state

@app.post("/cycle")
def cycle():
    if not state["running"]:
        state["last_error"] = "Machine is stopped"
        write_influx()
        return state

    state["cycle_time"] += 1
    state["temperature"] = round(state["temperature"] + random.uniform(0.1, 1.8), 1)
    defect_reasons = ["Missing ink container", "Tip alignment failed", "Cap not fitted", "Overheating"]

    if state["temperature"] > 75:
        state["running"] = False
        state["defects"] += 1
        state["last_error"] = "Overheating"
    elif random.random() < 0.15:
        state["defects"] += 1
        state["last_error"] = random.choice(defect_reasons[:3])
    else:
        state["good_parts"] += 1
        state["last_error"] = "None"

    write_influx()
    return state
