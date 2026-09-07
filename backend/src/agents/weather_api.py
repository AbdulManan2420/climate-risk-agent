import requests
import os
from typing import Dict, Any
import time
import json
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

class WeatherAPI:
    """Fetch real-time weather data from OpenWeather API"""
    
    def __init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        self.base_url = "https://api.openweathermap.org/data/2.5"
        
        # Cache to avoid hitting API limits
        self.cache = {}
        self.cache_timeout = 300  # 5 minutes
    
    def get_weather(self, lat: float, lon: float) -> Dict[str, Any]:
        """Get weather data for coordinates"""
        
        cache_key = f"{lat:.2f}_{lon:.2f}"
        
        # Check cache
        if cache_key in self.cache:
            cached_data, timestamp = self.cache[cache_key]
            if time.time() - timestamp < self.cache_timeout:
                return cached_data
        
        # If no API key or API fails, return simulated data
        if not self.api_key:
            print("⚠️ No OpenWeather API key found. Using simulated weather data.")
            weather_data = self._simulate_weather(lat, lon)
            self.cache[cache_key] = (weather_data, time.time())
            return weather_data
        
        try:
            # Current weather
            current_url = f"{self.base_url}/weather"
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": "metric"
            }
            
            response = requests.get(current_url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                # Get forecast (for rainfall prediction)
                forecast_url = f"{self.base_url}/forecast"
                forecast_params = {
                    "lat": lat,
                    "lon": lon,
                    "appid": self.api_key,
                    "units": "metric",
                    "cnt": 8  # 8 * 3 hours = 24 hours
                }
                
                try:
                    forecast_response = requests.get(forecast_url, params=forecast_params, timeout=10)
                    forecast_data = forecast_response.json() if forecast_response.status_code == 200 else {}
                except:
                    forecast_data = {}
                
                weather_data = {
                    "current": {
                        "temperature": data.get("main", {}).get("temp", 0),
                        "feels_like": data.get("main", {}).get("feels_like", 0),
                        "humidity": data.get("main", {}).get("humidity", 0),
                        "pressure": data.get("main", {}).get("pressure", 0),
                        "wind_speed": data.get("wind", {}).get("speed", 0),
                        "wind_direction": data.get("wind", {}).get("deg", 0),
                        "rain_1h": data.get("rain", {}).get("1h", 0),
                        "rain_3h": data.get("rain", {}).get("3h", 0),
                        "clouds": data.get("clouds", {}).get("all", 0),
                        "conditions": data.get("weather", [{}])[0].get("description", "Unknown"),
                        "icon": data.get("weather", [{}])[0].get("icon", "01d"),
                        "city": data.get("name", "Unknown"),
                        "country": data.get("sys", {}).get("country", "Unknown")
                    },
                    "forecast": self._parse_forecast(forecast_data),
                    "timestamp": time.time(),
                    "api_used": True
                }
                
                # Cache the result
                self.cache[cache_key] = (weather_data, time.time())
                return weather_data
            else:
                print(f"⚠️ Weather API error {response.status_code}. Using simulated data.")
                weather_data = self._simulate_weather(lat, lon)
                self.cache[cache_key] = (weather_data, time.time())
                return weather_data
                
        except Exception as e:
            print(f"⚠️ Weather API exception: {e}. Using simulated data.")
            weather_data = self._simulate_weather(lat, lon)
            self.cache[cache_key] = (weather_data, time.time())
            return weather_data
    
    def _parse_forecast(self, forecast_data: Dict) -> Dict:
        """Parse forecast data"""
        if not forecast_data or "list" not in forecast_data:
            return {
                "rain_prediction_mm": 0,
                "storm_risk": "Low",
                "max_wind_speed": 0,
                "max_temp": 0,
                "min_temp": 0
            }
        
        total_rain = 0
        max_wind = 0
        max_temp = -100
        min_temp = 100
        
        for item in forecast_data.get("list", []):
            # Rain
            rain = item.get("rain", {}).get("3h", 0)
            total_rain += rain
            
            # Wind
            wind = item.get("wind", {}).get("speed", 0)
            if wind > max_wind:
                max_wind = wind
            
            # Temperature
            temp = item.get("main", {}).get("temp", 0)
            if temp > max_temp:
                max_temp = temp
            if temp < min_temp:
                min_temp = temp
        
        # Determine storm risk
        if max_wind > 20:
            storm_risk = "High"
        elif max_wind > 10:
            storm_risk = "Moderate"
        else:
            storm_risk = "Low"
        
        return {
            "rain_prediction_mm": round(total_rain, 1),
            "max_wind_speed": round(max_wind, 1),
            "storm_risk": storm_risk,
            "max_temp": round(max_temp, 1),
            "min_temp": round(min_temp, 1)
        }
    
    def _simulate_weather(self, lat: float, lon: float) -> Dict:
        """Simulate weather when API is not available"""
        import random
        
        # Use location hash for deterministic but realistic values
        seed = abs(int(lat * 1000 + lon * 1000)) % 1000
        
        # Base temperature based on latitude
        base_temp = 25 - abs(lat) * 0.3
        if lat < 0:
            base_temp = 25 - abs(lat) * 0.2
        
        # Season based on month
        import datetime
        month = datetime.datetime.now().month
        is_northern_summer = month in [6, 7, 8]
        is_southern_summer = month in [12, 1, 2]
        
        if lat > 0 and is_northern_summer:
            base_temp += 5
        elif lat > 0:
            base_temp -= 5
        elif lat < 0 and is_southern_summer:
            base_temp += 5
        elif lat < 0:
            base_temp -= 5
        
        # Random variations
        temp = base_temp + random.randint(-8, 8)
        
        return {
            "current": {
                "temperature": round(temp, 1),
                "feels_like": round(temp - 2 + random.randint(-3, 3), 1),
                "humidity": random.randint(30, 90),
                "pressure": 1013 + random.randint(-20, 20),
                "wind_speed": round(random.randint(0, 15) + random.random(), 1),
                "wind_direction": random.randint(0, 360),
                "rain_1h": random.randint(0, 5) * 0.5,
                "rain_3h": random.randint(0, 15) * 0.5,
                "clouds": random.randint(0, 100),
                "conditions": ["clear sky", "few clouds", "scattered clouds", "broken clouds", "light rain", "moderate rain"][random.randint(0, 5)],
                "icon": ["01d", "02d", "03d", "04d", "10d", "10d"][random.randint(0, 5)],
                "city": "Unknown",
                "country": "Unknown"
            },
            "forecast": {
                "rain_prediction_mm": round(random.randint(0, 25) + random.random(), 1),
                "max_wind_speed": round(random.randint(0, 25) + random.random(), 1),
                "storm_risk": ["Low", "Moderate", "High"][random.randint(0, 2)],
                "max_temp": round(temp + random.randint(2, 8), 1),
                "min_temp": round(temp - random.randint(2, 8), 1)
            },
            "timestamp": time.time(),
            "api_used": False,
            "simulated": True
        }