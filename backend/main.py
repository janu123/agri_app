from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Agri-Geospatial AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.analytics import simulate_ndvi

class PolygonRequest(BaseModel):
    coordinates: List[List[float]]

@app.get("/")
async def root():
    return {"message": "Agri-AI Backend is running"}

@app.post("/analyze-field")
async def analyze_field(request: PolygonRequest):
    # Process coordinates and return simulated analysis
    results = simulate_ndvi(request.coordinates)
    return {
        "status": "success",
        "analysis": results
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
