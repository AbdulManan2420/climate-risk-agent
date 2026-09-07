from geopy.geocoders import Nominatim
import requests

# Complete location database - No LLM, pure knowledge!

LOCATION_DATABASE = {
    # ============ PAKISTAN ============
    "karachi": {
        "country": "Pakistan",
        "lat": 24.86,
        "lon": 67.01,
        "elevation_meters": 8,
        "population": 14910000,
        "climate": "Arid",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Moderate",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 200,
        "historical_floods": ["2007", "2011", "2022"],
        "vulnerability_factors": [
            "Low elevation",
            "Poor drainage system",
            "Urban flooding",
            "Sea level rise",
            "Dense population"
        ]
    },
    "lahore": {
        "country": "Pakistan",
        "lat": 31.52,
        "lon": 74.35,
        "elevation_meters": 217,
        "population": 11126000,
        "climate": "Semi-arid",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 620,
        "historical_floods": ["2010", "2014", "2019"],
        "vulnerability_factors": [
            "River Ravi flooding",
            "Urban flooding",
            "Air pollution",
            "Urban heat island"
        ]
    },
    "islamabad": {
        "country": "Pakistan",
        "lat": 33.68,
        "lon": 73.05,
        "elevation_meters": 540,
        "population": 1015000,
        "climate": "Humid subtropical",
        "coastal": "no",
        "flood_risk_base": "Low",
        "earthquake_risk": "Moderate",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 1140,
        "historical_floods": ["2010", "2014", "2021"],
        "vulnerability_factors": [
            "Landslides",
            "Flash floods",
            "Earthquake zone",
            "Urban flooding"
        ]
    },
    "rawalpindi": {
        "country": "Pakistan",
        "lat": 33.60,
        "lon": 73.04,
        "elevation_meters": 508,
        "population": 2098000,
        "climate": "Humid subtropical",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Moderate",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 1000,
        "historical_floods": ["2010", "2014", "2021"],
        "vulnerability_factors": [
            "Flash floods",
            "Urban flooding",
            "Earthquake zone",
            "Urban development"
        ]
    },
    "peshawar": {
        "country": "Pakistan",
        "lat": 33.99,
        "lon": 71.51,
        "elevation_meters": 331,
        "population": 1970000,
        "climate": "Semi-arid",
        "coastal": "no",
        "flood_risk_base": "High",
        "earthquake_risk": "Moderate",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 400,
        "historical_floods": ["2010", "2014", "2022"],
        "vulnerability_factors": [
            "River flooding",
            "Flash floods",
            "Earthquake zone",
            "Mountainous terrain"
        ]
    },
    "quetta": {
        "country": "Pakistan",
        "lat": 30.18,
        "lon": 67.00,
        "elevation_meters": 1680,
        "population": 1001000,
        "climate": "Cold desert",
        "coastal": "no",
        "flood_risk_base": "Low",
        "earthquake_risk": "High",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 250,
        "historical_floods": ["2008", "2015", "2022"],
        "vulnerability_factors": [
            "Earthquake zone",
            "Flash floods",
            "Drought",
            "Mountainous terrain"
        ]
    },
    "faisalabad": {
        "country": "Pakistan",
        "lat": 31.45,
        "lon": 73.13,
        "elevation_meters": 184,
        "population": 3200000,
        "climate": "Semi-arid",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 450,
        "historical_floods": ["2010", "2014"],
        "vulnerability_factors": [
            "Urban flooding",
            "Agricultural runoff",
            "Drainage issues"
        ]
    },
    "multan": {
        "country": "Pakistan",
        "lat": 30.15,
        "lon": 71.43,
        "elevation_meters": 122,
        "population": 1900000,
        "climate": "Arid",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 186,
        "historical_floods": ["2010", "2014"],
        "vulnerability_factors": [
            "River Chenab flooding",
            "Extreme heat",
            "Drought"
        ]
    },
    "hyderabad_pk": {
        "country": "Pakistan",
        "lat": 25.39,
        "lon": 68.37,
        "elevation_meters": 13,
        "population": 1700000,
        "climate": "Arid",
        "coastal": "no",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "Moderate",
        "avg_annual_rainfall_mm": 175,
        "historical_floods": ["2010", "2011", "2022"],
        "vulnerability_factors": [
            "River Indus flooding",
            "Low elevation",
            "Drought"
        ]
    },
    
    # ============ INDIA ============
    "mumbai": {
        "country": "India",
        "lat": 19.07,
        "lon": 72.87,
        "elevation_meters": 14,
        "population": 20411000,
        "climate": "Tropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Moderate",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 2420,
        "historical_floods": ["2005", "2017", "2020"],
        "vulnerability_factors": [
            "Low elevation",
            "Dense population",
            "Poor drainage",
            "Coastal location",
            "Heavy monsoon rains"
        ]
    },
    "delhi": {
        "country": "India",
        "lat": 28.61,
        "lon": 77.23,
        "elevation_meters": 216,
        "population": 29617000,
        "climate": "Semi-arid",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "High",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 780,
        "historical_floods": ["2010", "2013", "2021"],
        "vulnerability_factors": [
            "River Yamuna flooding",
            "Urban heat island effect",
            "Air pollution",
            "Dense population"
        ]
    },
    "kolkata": {
        "country": "India",
        "lat": 22.57,
        "lon": 88.36,
        "elevation_meters": 9,
        "population": 14980000,
        "climate": "Tropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 1750,
        "historical_floods": ["2009", "2013", "2019"],
        "vulnerability_factors": [
            "Low elevation",
            "Hooghly River",
            "Cyclone risk",
            "Urban flooding"
        ]
    },
    "chennai": {
        "country": "India",
        "lat": 13.08,
        "lon": 80.27,
        "elevation_meters": 6,
        "population": 10420000,
        "climate": "Tropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 1400,
        "historical_floods": ["2015", "2021"],
        "vulnerability_factors": [
            "Low elevation",
            "Coastal location",
            "Cyclone risk",
            "Urban flooding"
        ]
    },
    "bangalore": {
        "country": "India",
        "lat": 12.97,
        "lon": 77.59,
        "elevation_meters": 920,
        "population": 13610000,
        "climate": "Tropical",
        "coastal": "no",
        "flood_risk_base": "Low",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 859,
        "historical_floods": ["2010", "2017"],
        "vulnerability_factors": [
            "Urban flooding",
            "Lake flooding",
            "Drought",
            "Infrastructure challenges"
        ]
    },
    "hyderabad_in": {
        "country": "India",
        "lat": 17.38,
        "lon": 78.48,
        "elevation_meters": 542,
        "population": 10120000,
        "climate": "Tropical",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 760,
        "historical_floods": ["2008", "2016", "2020"],
        "vulnerability_factors": [
            "Urban flooding",
            "Lake flooding",
            "Drought"
        ]
    },
    
    # ============ USA ============
    "miami": {
        "country": "USA",
        "lat": 25.76,
        "lon": -80.19,
        "elevation_meters": 2,
        "population": 442000,
        "climate": "Tropical",
        "coastal": "yes",
        "flood_risk_base": "Extreme",
        "earthquake_risk": "Low",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 1570,
        "historical_floods": ["2005", "2012", "2017", "2022"],
        "vulnerability_factors": [
            "Very low elevation",
            "Sea level rise",
            "Hurricane risk",
            "Storm surge",
            "Coastal erosion"
        ]
    },
    "los angeles": {
        "country": "USA",
        "lat": 34.05,
        "lon": -118.24,
        "elevation_meters": 89,
        "population": 3898000,
        "climate": "Mediterranean",
        "coastal": "yes",
        "flood_risk_base": "Low",
        "earthquake_risk": "High",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 380,
        "historical_floods": ["2010", "2018"],
        "vulnerability_factors": [
            "Earthquake fault lines",
            "Wildfire risk",
            "Drought",
            "Urban sprawl"
        ]
    },
    "new york": {
        "country": "USA",
        "lat": 40.71,
        "lon": -74.00,
        "elevation_meters": 10,
        "population": 8400000,
        "climate": "Temperate",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Moderate",
        "avg_annual_rainfall_mm": 1200,
        "historical_floods": ["2012", "2017", "2021"],
        "vulnerability_factors": [
            "Coastal location",
            "Storm surge",
            "Urban infrastructure",
            "Dense population"
        ]
    },
    "new orleans": {
        "country": "USA",
        "lat": 29.95,
        "lon": -90.07,
        "elevation_meters": -1.5,
        "population": 390000,
        "climate": "Humid subtropical",
        "coastal": "yes",
        "flood_risk_base": "Extreme",
        "earthquake_risk": "Low",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 1600,
        "historical_floods": ["2005", "2012", "2020"],
        "vulnerability_factors": [
            "Below sea level",
            "Levee system",
            "Hurricane risk",
            "Land subsidence",
            "Storm surge"
        ]
    },
    "houston": {
        "country": "USA",
        "lat": 29.76,
        "lon": -95.36,
        "elevation_meters": 15,
        "population": 2300000,
        "climate": "Humid subtropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 1250,
        "historical_floods": ["2015", "2017", "2020"],
        "vulnerability_factors": [
            "Flat terrain",
            "Urban development",
            "Bayou flooding",
            "Hurricane risk"
        ]
    },
    "san francisco": {
        "country": "USA",
        "lat": 37.77,
        "lon": -122.42,
        "elevation_meters": 16,
        "population": 870000,
        "climate": "Mediterranean",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Extreme",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 600,
        "historical_floods": ["2010", "2016"],
        "vulnerability_factors": [
            "Earthquake fault lines",
            "Tsunami risk",
            "Sea level rise",
            "Urban infrastructure"
        ]
    },
    "seattle": {
        "country": "USA",
        "lat": 47.61,
        "lon": -122.33,
        "elevation_meters": 53,
        "population": 750000,
        "climate": "Temperate",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "High",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 950,
        "historical_floods": ["2010", "2015", "2020"],
        "vulnerability_factors": [
            "Earthquake risk",
            "Tsunami risk",
            "Urban flooding",
            "Landslides"
        ]
    },
    
    # ============ UK & EUROPE ============
    "london": {
        "country": "UK",
        "lat": 51.51,
        "lon": -0.13,
        "elevation_meters": 11,
        "population": 8982000,
        "climate": "Temperate",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Moderate",
        "avg_annual_rainfall_mm": 690,
        "historical_floods": ["2013", "2016", "2021"],
        "vulnerability_factors": [
            "River Thames flooding",
            "Urban runoff",
            "Storm surges",
            "Urban infrastructure"
        ]
    },
    "paris": {
        "country": "France",
        "lat": 48.86,
        "lon": 2.35,
        "elevation_meters": 35,
        "population": 11060000,
        "climate": "Temperate",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 650,
        "historical_floods": ["2016", "2018", "2021"],
        "vulnerability_factors": [
            "River Seine flooding",
            "Urban flooding",
            "Infrastructure challenges"
        ]
    },
    "berlin": {
        "country": "Germany",
        "lat": 52.52,
        "lon": 13.40,
        "elevation_meters": 34,
        "population": 3645000,
        "climate": "Temperate",
        "coastal": "no",
        "flood_risk_base": "Low",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 570,
        "historical_floods": ["2013", "2019"],
        "vulnerability_factors": [
            "River Spree flooding",
            "Urban flooding",
            "Climate change impacts"
        ]
    },
    
    # ============ ASIA ============
    "tokyo": {
        "country": "Japan",
        "lat": 35.68,
        "lon": 139.69,
        "elevation_meters": 40,
        "population": 13960000,
        "climate": "Temperate",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Extreme",
        "cyclone_risk": "Moderate",
        "avg_annual_rainfall_mm": 1530,
        "historical_floods": ["2015", "2019"],
        "vulnerability_factors": [
            "Tsunami risk",
            "Earthquake vulnerability",
            "Dense population",
            "Coastal location"
        ]
    },
    "singapore": {
        "country": "Singapore",
        "lat": 1.35,
        "lon": 103.82,
        "elevation_meters": 15,
        "population": 5643000,
        "climate": "Tropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 2300,
        "historical_floods": ["2010", "2017", "2021"],
        "vulnerability_factors": [
            "Low elevation",
            "Urban flooding",
            "Sea level rise",
            "Dense population"
        ]
    },
    "dubai": {
        "country": "UAE",
        "lat": 25.20,
        "lon": 55.27,
        "elevation_meters": 16,
        "population": 3500000,
        "climate": "Arid",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 100,
        "historical_floods": ["2016", "2019", "2021"],
        "vulnerability_factors": [
            "Flash floods",
            "Extreme heat",
            "Desert environment",
            "Urban development"
        ]
    },
    "beijing": {
        "country": "China",
        "lat": 39.90,
        "lon": 116.40,
        "elevation_meters": 43,
        "population": 21540000,
        "climate": "Semi-arid",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "High",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 600,
        "historical_floods": ["2012", "2016", "2021"],
        "vulnerability_factors": [
            "Urban flooding",
            "Air pollution",
            "Earthquake risk",
            "Dense population"
        ]
    },
    "shanghai": {
        "country": "China",
        "lat": 31.23,
        "lon": 121.47,
        "elevation_meters": 4,
        "population": 24870000,
        "climate": "Humid subtropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 1200,
        "historical_floods": ["2013", "2017", "2021"],
        "vulnerability_factors": [
            "Low elevation",
            "Coastal location",
            "Sea level rise",
            "Dense population"
        ]
    },
    "hong kong": {
        "country": "China",
        "lat": 22.32,
        "lon": 114.17,
        "elevation_meters": 32,
        "population": 7480000,
        "climate": "Tropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 2400,
        "historical_floods": ["2010", "2017", "2021"],
        "vulnerability_factors": [
            "Coastal location",
            "Typhoon risk",
            "Urban flooding",
            "Dense population"
        ]
    },
    
    # ============ AUSTRALIA ============
    "sydney": {
        "country": "Australia",
        "lat": -33.87,
        "lon": 151.21,
        "elevation_meters": 6,
        "population": 5312000,
        "climate": "Temperate",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "Moderate",
        "avg_annual_rainfall_mm": 1200,
        "historical_floods": ["2016", "2020", "2022"],
        "vulnerability_factors": [
            "Coastal location",
            "Storm surges",
            "Bushfire risk",
            "Urban flooding"
        ]
    },
    "melbourne": {
        "country": "Australia",
        "lat": -37.81,
        "lon": 144.96,
        "elevation_meters": 31,
        "population": 5040000,
        "climate": "Temperate",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 650,
        "historical_floods": ["2010", "2016", "2021"],
        "vulnerability_factors": [
            "Coastal location",
            "Urban flooding",
            "Bushfire risk"
        ]
    },
    "brisbane": {
        "country": "Australia",
        "lat": -27.47,
        "lon": 153.03,
        "elevation_meters": 12,
        "population": 2470000,
        "climate": "Subtropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "High",
        "avg_annual_rainfall_mm": 1140,
        "historical_floods": ["2011", "2013", "2017"],
        "vulnerability_factors": [
            "Low elevation",
            "Coastal location",
            "Cyclone risk",
            "Urban flooding"
        ]
    },
    
    # ============ MIDDLE EAST ============
    "riyadh": {
        "country": "Saudi Arabia",
        "lat": 24.71,
        "lon": 46.67,
        "elevation_meters": 600,
        "population": 7700000,
        "climate": "Desert",
        "coastal": "no",
        "flood_risk_base": "Low",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 100,
        "historical_floods": ["2015", "2018"],
        "vulnerability_factors": [
            "Flash floods",
            "Extreme heat",
            "Drought",
            "Water scarcity"
        ]
    },
    "doha": {
        "country": "Qatar",
        "lat": 25.29,
        "lon": 51.53,
        "elevation_meters": 10,
        "population": 2400000,
        "climate": "Arid",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 75,
        "historical_floods": ["2015", "2019"],
        "vulnerability_factors": [
            "Flash floods",
            "Coastal location",
            "Extreme heat",
            "Water scarcity"
        ]
    },
    
    # ============ AFRICA ============
    "cairo": {
        "country": "Egypt",
        "lat": 30.04,
        "lon": 31.24,
        "elevation_meters": 23,
        "population": 21250000,
        "climate": "Desert",
        "coastal": "no",
        "flood_risk_base": "Low",
        "earthquake_risk": "Moderate",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 25,
        "historical_floods": ["2010", "2018", "2020"],
        "vulnerability_factors": [
            "River Nile flooding",
            "Extreme heat",
            "Drought",
            "Air pollution"
        ]
    },
    "cape town": {
        "country": "South Africa",
        "lat": -33.92,
        "lon": 18.42,
        "elevation_meters": 5,
        "population": 4700000,
        "climate": "Mediterranean",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 515,
        "historical_floods": ["2010", "2017", "2020"],
        "vulnerability_factors": [
            "Coastal location",
            "Drought",
            "Wildfire risk",
            "Water scarcity"
        ]
    },
    "nairobi": {
        "country": "Kenya",
        "lat": -1.29,
        "lon": 36.82,
        "elevation_meters": 1795,
        "population": 4500000,
        "climate": "Subtropical",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 890,
        "historical_floods": ["2015", "2018", "2021"],
        "vulnerability_factors": [
            "Urban flooding",
            "Landslides",
            "Infrastructure challenges"
        ]
    },
    
    # ============ SOUTH AMERICA ============
    "sao paulo": {
        "country": "Brazil",
        "lat": -23.55,
        "lon": -46.63,
        "elevation_meters": 760,
        "population": 12300000,
        "climate": "Subtropical",
        "coastal": "no",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 1400,
        "historical_floods": ["2010", "2016", "2019"],
        "vulnerability_factors": [
            "Urban flooding",
            "Landslides",
            "Dense population",
            "Infrastructure challenges"
        ]
    },
    "rio de janeiro": {
        "country": "Brazil",
        "lat": -22.91,
        "lon": -43.20,
        "elevation_meters": 5,
        "population": 6770000,
        "climate": "Tropical",
        "coastal": "yes",
        "flood_risk_base": "High",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 1170,
        "historical_floods": ["2010", "2013", "2020"],
        "vulnerability_factors": [
            "Coastal location",
            "Landslides",
            "Urban flooding",
            "Dense population"
        ]
    },
    "buenos aires": {
        "country": "Argentina",
        "lat": -34.60,
        "lon": -58.38,
        "elevation_meters": 25,
        "population": 15300000,
        "climate": "Temperate",
        "coastal": "yes",
        "flood_risk_base": "Moderate",
        "earthquake_risk": "Low",
        "cyclone_risk": "Low",
        "avg_annual_rainfall_mm": 1140,
        "historical_floods": ["2010", "2013", "2018"],
        "vulnerability_factors": [
            "Coastal location",
            "Urban flooding",
            "Dense population"
        ]
    }
}

def get_location_data(location: str):
    """Get curated data or geocode an unknown city worldwide."""
    location_lower = location.lower().strip()
    
    # Exact match
    if location_lower in LOCATION_DATABASE:
        return LOCATION_DATABASE[location_lower].copy()
    
    # Partial match
    for key in LOCATION_DATABASE:
        if key in location_lower or location_lower in key:
            return LOCATION_DATABASE[key].copy()
    
    # Try removing spaces
    location_no_spaces = location_lower.replace(" ", "")
    for key in LOCATION_DATABASE:
        if key.replace(" ", "") == location_no_spaces:
            return LOCATION_DATABASE[key].copy()

    # Open-Meteo geocoding is a reliable server-side fallback for any city.
    try:
        response = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": location, "count": 1, "language": "en", "format": "json"},
            timeout=8,
        )
        result = response.json().get("results", [{}])[0]
    except (requests.RequestException, ValueError, IndexError):
        result = {}

    if result.get("latitude") is not None and result.get("longitude") is not None:
        return {
            "country": result.get("country", "Unknown"),
            "lat": result["latitude"],
            "lon": result["longitude"],
            "elevation_meters": 50,
            "population": 0,
            "climate": "Temperate",
            "coastal": "no",
            "flood_risk_base": "Moderate",
            "earthquake_risk": "Moderate",
            "cyclone_risk": "Low",
            "avg_annual_rainfall_mm": 800,
            "historical_floods": [],
            "vulnerability_factors": ["Worldwide location matched by geocoding"],
        }
    
    return None

def get_all_locations():
    """Get list of all supported locations"""
    return list(LOCATION_DATABASE.keys())

def search_location(query: str):
    """Search location by partial name"""
    query_lower = query.lower().strip()
    results = []
    
    for key in LOCATION_DATABASE:
        if query_lower in key or key in query_lower:
            results.append(key)
    
    return results[:10]  # Return top 10 matches

def get_country_locations(country: str):
    """Get all locations in a country"""
    country_lower = country.lower()
    results = []
    
    for key, data in LOCATION_DATABASE.items():
        if data.get("country", "").lower() == country_lower:
            results.append(key)
    
    return results