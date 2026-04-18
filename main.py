from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List
import psutil
import numpy as np
import uvicorn
from cpu_usage_calculator import (
    trapezoidal_rule,
    simpsons_one_third_rule,
    simple_average_area,
    generate_synthetic_data,
)

app = FastAPI()

class IntegrationRequest(BaseModel):
    y_data: List[float]
    h: float

@app.get("/", response_class=HTMLResponse)
async def get_index():
    with open("index.html", "r") as f:
        return f.read()

@app.get("/api/cpu")
async def get_cpu():
    # Returns instantaneous CPU usage
    return {"cpu": psutil.cpu_percent(interval=0.1)}

@app.get("/api/synthetic")
async def get_synthetic(points: int = 21):
    x_full, y_full = generate_synthetic_data(points)
    return {
        "x": [float(x) for x in x_full],
        "y": [float(y) for y in y_full]
    }

@app.post("/api/integrate")
async def integrate(req: IntegrationRequest):
    y_arr = np.array(req.y_data)
    
    # Calculate integration values using the imported functions
    trap_area = trapezoidal_rule(y_arr, req.h)
    simp_area = simpsons_one_third_rule(y_arr, req.h)
    avg_area = simple_average_area(y_arr, req.h * (len(req.y_data) - 1))
    
    return {
        "trapezoidal": float(trap_area),
        "simpson": float(simp_area),
        "average": float(avg_area)
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8502, reload=True)
