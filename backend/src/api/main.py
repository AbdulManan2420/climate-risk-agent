from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import os
from src.core.coordinator import Coordinator

app = FastAPI(
    title="Climate Risk Agent API",
    description="🌍 Real-time climate risk assessment for any location",
    version="1.0.0"
)

# Comma-separated origins can be overridden by the deployment environment.
cors_origins = [
    origin.strip().rstrip("/")
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,https://atmos-climate-risk-pk.web.app,https://atmos-climate-risk-pk.firebaseapp.com",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class LocationRequest(BaseModel):
    location: str

class RiskResponse(BaseModel):
    location: str
    country: str
    coordinates: Dict[str, float]
    risk_level: str
    risk_score: float
    weather: Dict[str, Any]
    risk_breakdown: Dict[str, str]
    recommendations: List[str]
    summary: str
    timestamp: str
    api_used: bool
    simulated: bool

# Initialize coordinator
coordinator = Coordinator()

@app.get("/")
async def root():
    return {
        "name": "🌍 Climate Risk Agent API",
        "version": "1.0.0",
        "status": "running",
        "description": "Real-time climate risk assessment using pure logic and weather data",
        "endpoints": {
            "POST /assess": "Get risk assessment for a location",
            "GET /locations": "Get all supported locations",
            "GET /locations/search": "Search locations",
            "GET /countries": "Get locations by country",
            "GET /health": "Health check"
        },
        "example": {
            "POST /assess": {
                "body": {"location": "Karachi"},
                "response": "Complete risk assessment with weather data"
            }
        }
    }

@app.post("/assess")
async def assess_risk(request: LocationRequest):
    """Get complete risk assessment for a location"""
    try:
        result = coordinator.process_query(request.location)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        # Format response for frontend
        return {
            "location": result["location"]["name"],
            "country": result["location"]["country"],
            "coordinates": result["location"]["coordinates"],
            "risk_level": result["risk_assessment"]["overall_risk"]["level"],
            "risk_score": result["risk_assessment"]["overall_risk"]["score"],
            "weather": {
                "current": result["weather"]["current"],
                "forecast": result["weather"]["forecast"]
            },
            "risk_breakdown": {
                "flood": result["risk_assessment"]["flood_risk"]["level"],
                "fire": result["risk_assessment"]["fire_risk"]["level"],
                "storm": result["risk_assessment"]["storm_risk"]["level"],
                "earthquake": result["risk_assessment"]["earthquake_risk"]["level"],
                "drought": result["risk_assessment"]["drought_risk"]["level"]
            },
            "recommendations": result["recommendations"],
            "summary": result["summary"],
            "timestamp": result["timestamp"],
            "api_used": result["weather"].get("api_used", False),
            "simulated": result["weather"].get("simulated", False)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/locations")
async def get_locations():
    """Get all supported locations"""
    return coordinator.get_supported_locations()

@app.get("/locations/search")
async def search_locations(q: str):
    """Search for locations by name"""
    from src.agents.location_knowledge import search_location
    results = search_location(q)
    return {"query": q, "results": results}

@app.get("/countries/{country}")
async def get_country_locations(country: str):
    """Get all locations in a specific country"""
    from src.agents.location_knowledge import get_country_locations
    results = get_country_locations(country)
    return {"country": country, "locations": results}

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "llm_used": False,
        "api_type": "Pure logic + Weather API",
        "locations_count": len(coordinator.get_supported_locations()["locations"])
    }
