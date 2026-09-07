from typing import Dict, Any
from datetime import datetime

class ResponseBuilder:
    """Build formatted responses without LLM"""
    
    def build_response(self, query: str, location_data: Dict, weather_data: Dict, risk_data: Dict) -> Dict:
        """Build complete response"""
        
        location = location_data.get("location", "Unknown")
        hazard = self._detect_hazard(query)
        
        return {
            "query": query,
            "timestamp": datetime.now().isoformat(),
            "location": {
                "name": location,
                "country": location_data.get("country", "Unknown"),
                "coordinates": {
                    "lat": location_data.get("lat", 0),
                    "lon": location_data.get("lon", 0)
                },
                "elevation": location_data.get("elevation_meters", 0),
                "population": location_data.get("population", 0),
                "climate": location_data.get("climate", "Unknown"),
                "coastal": location_data.get("coastal", "no")
            },
            "weather": {
                "current": weather_data.get("current", {}),
                "forecast": weather_data.get("forecast", {}),
                "timestamp": datetime.fromtimestamp(weather_data.get("timestamp", 0)).isoformat() if weather_data.get("timestamp") else None,
                "api_used": weather_data.get("api_used", False),
                "simulated": weather_data.get("simulated", False)
            },
            "risk_assessment": risk_data,
            "summary": self._generate_summary(location, hazard, risk_data),
            "recommendations": risk_data.get("recommendations", []),
            "risk_factors": risk_data.get("risk_factors", []),
            "historical_context": self._get_historical_context(location_data)
        }
    
    def _detect_hazard(self, query: str) -> str:
        """Detect hazard from query"""
        query_lower = query.lower()
        hazards = {
            "flood": ["flood", "flooding", "water"],
            "fire": ["fire", "wildfire", "burn"],
            "storm": ["storm", "hurricane", "cyclone", "typhoon"],
            "drought": ["drought", "dry", "water shortage"],
            "earthquake": ["earthquake", "quake", "seismic"]
        }
        
        for hazard, keywords in hazards.items():
            for keyword in keywords:
                if keyword in query_lower:
                    return hazard
        
        return "general"
    
    def _generate_summary(self, location: str, hazard: str, risk_data: Dict) -> str:
        """Generate summary without LLM"""
        overall = risk_data.get("overall_risk", {}).get("level", "Moderate")
        flood_level = risk_data.get("flood_risk", {}).get("level", "Moderate")
        fire_level = risk_data.get("fire_risk", {}).get("level", "Moderate")
        storm_level = risk_data.get("storm_risk", {}).get("level", "Moderate")
        earthquake_level = risk_data.get("earthquake_risk", {}).get("level", "Moderate")
        drought_level = risk_data.get("drought_risk", {}).get("level", "Moderate")
        
        factors = risk_data.get("risk_factors", [])[:3]
        
        # Build summary based on detected hazard
        if hazard != "general":
            hazard_risk = risk_data.get(f"{hazard}_risk", {}).get("level", "")
            summary = f"{location} faces {hazard_risk} {hazard} risk."
        else:
            summary = f"{location} has {overall} overall climate risk."
        
        # Add key risk details
        risk_details = []
        if flood_level in ["High", "Extreme"]:
            risk_details.append(f"flood ({flood_level})")
        if fire_level in ["High", "Extreme"]:
            risk_details.append(f"fire ({fire_level})")
        if storm_level in ["High", "Extreme"]:
            risk_details.append(f"storm ({storm_level})")
        if earthquake_level in ["High", "Extreme"]:
            risk_details.append(f"earthquake ({earthquake_level})")
        if drought_level in ["High", "Extreme"]:
            risk_details.append(f"drought ({drought_level})")
        
        if risk_details:
            summary += f" Key risks: {', '.join(risk_details)}."
        
        if factors:
            summary += f" Contributing factors: {', '.join(factors)}."
        
        return summary
    
    def _get_historical_context(self, location_data: Dict) -> Dict:
        """Get historical events from database"""
        return {
            "historical_floods": location_data.get("historical_floods", []),
            "vulnerability_factors": location_data.get("vulnerability_factors", [])
        }