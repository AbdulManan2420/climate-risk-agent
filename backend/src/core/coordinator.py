from typing import Dict, Any, Optional
from src.agents.location_knowledge import get_location_data, get_all_locations, search_location
from src.agents.weather_api import WeatherAPI
from src.agents.risk_calculator import RiskCalculator
from src.agents.response_builder import ResponseBuilder

class Coordinator:
    def __init__(self):
        self.weather_api = WeatherAPI()
        self.risk_calculator = RiskCalculator()
        self.response_builder = ResponseBuilder()
    
    def process_query(self, location: str) -> Dict[str, Any]:
        """Process location query without LLM"""
        
        # Clean location input
        location = location.strip()
        
        if not location:
            return {
                "error": "Please enter a location",
                "supported_locations": get_all_locations()
            }
        
        # Get location data from database
        location_data = get_location_data(location)
        
        if not location_data:
            # Try to find similar locations
            suggestions = search_location(location)
            if suggestions:
                return {
                    "error": f"Location '{location}' not found. Did you mean: {', '.join(suggestions[:5])}?",
                    "suggestions": suggestions[:5],
                    "supported_locations": get_all_locations()
                }
            else:
                return {
                    "error": f"Location '{location}' not found in our database.",
                    "supported_locations": get_all_locations()
                }
        
        # Add location name
        location_data["location"] = location
        
        # Get weather data
        weather_data = self.weather_api.get_weather(
            location_data["lat"],
            location_data["lon"]
        )
        
        # Calculate risks
        risk_data = self.risk_calculator.calculate_risk(
            location_data,
            weather_data
        )
        
        # Build response
        response = self.response_builder.build_response(
            location,
            location_data,
            weather_data,
            risk_data
        )
        
        return response
    
    def get_supported_locations(self) -> Dict[str, Any]:
        """Get list of all supported locations grouped by country"""
        from src.agents.location_knowledge import LOCATION_DATABASE
        
        locations_by_country = {}
        for name, data in LOCATION_DATABASE.items():
            country = data.get("country", "Unknown")
            if country not in locations_by_country:
                locations_by_country[country] = []
            locations_by_country[country].append(name)
        
        return {
            "total": len(LOCATION_DATABASE),
            "countries": len(locations_by_country),
            "locations": locations_by_country
        }