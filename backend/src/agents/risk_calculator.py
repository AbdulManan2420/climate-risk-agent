from typing import Dict, Any, List
import math

class RiskCalculator:
    """
    Pure logic-based risk calculation
    No LLM! Uses formulas and hardcoded data
    """
    
    def calculate_risk(self, location_data: Dict, weather_data: Dict) -> Dict:
        """
        Calculate risk scores for different hazards
        """
        
        # Extract location data
        elevation = location_data.get("elevation_meters", 50)
        rainfall = location_data.get("avg_annual_rainfall_mm", 1000)
        coastal = location_data.get("coastal", "no")
        base_flood_risk = location_data.get("flood_risk_base", "Moderate")
        climate = location_data.get("climate", "Temperate")
        earthquake_risk_base = location_data.get("earthquake_risk", "Low")
        cyclone_risk_base = location_data.get("cyclone_risk", "Low")
        
        # Extract weather data
        current_temp = weather_data.get("current", {}).get("temperature", 25)
        current_rain = weather_data.get("current", {}).get("rain_3h", 0)
        wind_speed = weather_data.get("current", {}).get("wind_speed", 5)
        humidity = weather_data.get("current", {}).get("humidity", 50)
        forecast_rain = weather_data.get("forecast", {}).get("rain_prediction_mm", 0)
        storm_risk = weather_data.get("forecast", {}).get("storm_risk", "Low")
        max_wind = weather_data.get("forecast", {}).get("max_wind_speed", 5)
        
        # === FLOOD RISK ===
        flood_score = self._calculate_flood_score(
            elevation, rainfall, coastal, base_flood_risk,
            current_rain, forecast_rain
        )
        
        # === FIRE RISK ===
        fire_score = self._calculate_fire_score(
            climate, current_temp, humidity, wind_speed, rainfall
        )
        
        # === STORM/CYCLONE RISK ===
        storm_score = self._calculate_storm_score(
            coastal, max_wind, storm_risk, cyclone_risk_base
        )
        
        # === EARTHQUAKE RISK ===
        earthquake_score = self._get_earthquake_score(earthquake_risk_base)
        
        # === DROUGHT RISK ===
        drought_score = self._calculate_drought_score(
            rainfall, current_temp, humidity, climate
        )
        
        # Overall risk
        risk_scores = [flood_score, fire_score, storm_score, earthquake_score, drought_score]
        overall_score = max(risk_scores) + 0.1 * (sum(risk_scores) / len(risk_scores))
        overall_score = min(overall_score, 1.0)
        
        # Risk factors
        risk_factors = self._get_risk_factors(location_data, weather_data, {
            "flood": flood_score,
            "fire": fire_score,
            "storm": storm_score,
            "earthquake": earthquake_score,
            "drought": drought_score
        })
        
        # Recommendations
        recommendations = self._get_recommendations(overall_score, location_data, {
            "flood": flood_score,
            "fire": fire_score,
            "storm": storm_score,
            "earthquake": earthquake_score,
            "drought": drought_score
        })
        
        return {
            "flood_risk": {
                "score": round(flood_score, 2),
                "level": self._score_to_level(flood_score)
            },
            "fire_risk": {
                "score": round(fire_score, 2),
                "level": self._score_to_level(fire_score)
            },
            "storm_risk": {
                "score": round(storm_score, 2),
                "level": self._score_to_level(storm_score)
            },
            "earthquake_risk": {
                "score": round(earthquake_score, 2),
                "level": self._score_to_level(earthquake_score)
            },
            "drought_risk": {
                "score": round(drought_score, 2),
                "level": self._score_to_level(drought_score)
            },
            "overall_risk": {
                "score": round(overall_score, 2),
                "level": self._score_to_level(overall_score)
            },
            "risk_factors": risk_factors,
            "recommendations": recommendations
        }
    
    def _calculate_flood_score(self, elevation, rainfall, coastal, base_risk, current_rain, forecast_rain) -> float:
        """Calculate flood risk score (0-1)"""
        score = 0
        
        # Elevation factor (lower = more flood risk)
        if elevation < 0:
            score += 0.5
        elif elevation < 5:
            score += 0.4
        elif elevation < 20:
            score += 0.3
        elif elevation < 50:
            score += 0.15
        elif elevation < 100:
            score += 0.05
        
        # Rainfall factor (high = more flood risk)
        if rainfall > 2500:
            score += 0.25
        elif rainfall > 2000:
            score += 0.2
        elif rainfall > 1500:
            score += 0.15
        elif rainfall > 1000:
            score += 0.1
        elif rainfall > 500:
            score += 0.05
        
        # Coastal factor
        if coastal == "yes":
            score += 0.15
        
        # Base risk
        base_scores = {"Low": 0.05, "Moderate": 0.15, "High": 0.25, "Extreme": 0.35}
        score += base_scores.get(base_risk, 0.1)
        
        # Current rain
        if current_rain > 30:
            score += 0.1
        elif current_rain > 15:
            score += 0.05
        elif current_rain > 5:
            score += 0.02
        
        # Forecast rain
        if forecast_rain > 40:
            score += 0.1
        elif forecast_rain > 20:
            score += 0.05
        elif forecast_rain > 10:
            score += 0.02
        
        return min(score, 1.0)
    
    def _calculate_fire_score(self, climate, temp, humidity, wind, rainfall) -> float:
        """Calculate fire risk score (0-1)"""
        score = 0
        
        # Temperature
        if temp > 40:
            score += 0.3
        elif temp > 35:
            score += 0.25
        elif temp > 30:
            score += 0.15
        elif temp > 25:
            score += 0.05
        
        # Humidity (low = more fire)
        if humidity < 15:
            score += 0.3
        elif humidity < 30:
            score += 0.2
        elif humidity < 45:
            score += 0.1
        elif humidity < 60:
            score += 0.05
        
        # Wind (high = more fire spread)
        if wind > 35:
            score += 0.2
        elif wind > 25:
            score += 0.15
        elif wind > 15:
            score += 0.05
        
        # Climate factor
        fire_prone_climates = ["Arid", "Semi-arid", "Mediterranean", "Desert"]
        if climate in fire_prone_climates:
            score += 0.15
        
        # Rainfall (low = more fire)
        if rainfall < 200:
            score += 0.15
        elif rainfall < 400:
            score += 0.1
        elif rainfall < 600:
            score += 0.05
        
        return min(score, 1.0)
    
    def _calculate_storm_score(self, coastal, max_wind, storm_risk, cyclone_risk_base) -> float:
        """Calculate storm risk score (0-1)"""
        score = 0
        
        # Coastal
        if coastal == "yes":
            score += 0.3
        
        # Wind speed
        if max_wind > 45:
            score += 0.25
        elif max_wind > 35:
            score += 0.2
        elif max_wind > 25:
            score += 0.15
        elif max_wind > 15:
            score += 0.05
        
        # Storm risk forecast
        storm_scores = {"Low": 0.05, "Moderate": 0.15, "High": 0.25}
        score += storm_scores.get(storm_risk, 0.05)
        
        # Cyclone risk base
        cyclone_scores = {"Low": 0.05, "Moderate": 0.2, "High": 0.35}
        score += cyclone_scores.get(cyclone_risk_base, 0.05)
        
        return min(score, 1.0)
    
    def _get_earthquake_score(self, earthquake_risk_base) -> float:
        """Get earthquake risk score"""
        scores = {"Low": 0.05, "Moderate": 0.25, "High": 0.5, "Extreme": 0.7}
        return scores.get(earthquake_risk_base, 0.05)
    
    def _calculate_drought_score(self, rainfall, temp, humidity, climate) -> float:
        """Calculate drought risk score (0-1)"""
        score = 0
        
        # Rainfall
        if rainfall < 100:
            score += 0.4
        elif rainfall < 250:
            score += 0.3
        elif rainfall < 400:
            score += 0.2
        elif rainfall < 600:
            score += 0.1
        
        # Temperature (high = more evaporation)
        if temp > 38:
            score += 0.2
        elif temp > 33:
            score += 0.15
        elif temp > 28:
            score += 0.05
        
        # Humidity
        if humidity < 25:
            score += 0.2
        elif humidity < 40:
            score += 0.1
        
        # Climate
        dry_climates = ["Arid", "Semi-arid", "Desert"]
        if climate in dry_climates:
            score += 0.15
        
        return min(score, 1.0)
    
    def _score_to_level(self, score: float) -> str:
        """Convert score to risk level"""
        if score >= 0.7:
            return "Extreme"
        elif score >= 0.5:
            return "High"
        elif score >= 0.3:
            return "Moderate"
        elif score >= 0.1:
            return "Low"
        else:
            return "Very Low"
    
    def _get_risk_factors(self, location_data: Dict, weather_data: Dict, scores: Dict) -> List[str]:
        """Get list of risk factors"""
        factors = []
        
        # Location factors
        vulnerability_factors = location_data.get("vulnerability_factors", [])
        factors.extend(vulnerability_factors)
        
        # Weather factors
        temp = weather_data.get("current", {}).get("temperature", 25)
        if temp > 35:
            factors.append("Extreme heat conditions")
        elif temp > 30:
            factors.append("High temperature")
        
        wind = weather_data.get("current", {}).get("wind_speed", 0)
        if wind > 30:
            factors.append("Strong winds")
        elif wind > 20:
            factors.append("Moderate winds")
        
        rain = weather_data.get("current", {}).get("rain_3h", 0)
        if rain > 20:
            factors.append("Heavy rainfall in last 3 hours")
        elif rain > 10:
            factors.append("Moderate rainfall")
        
        forecast_rain = weather_data.get("forecast", {}).get("rain_prediction_mm", 0)
        if forecast_rain > 30:
            factors.append("Heavy rain forecasted")
        
        # Risk-based factors
        if scores.get("flood", 0) > 0.5:
            factors.append("High flood risk based on current conditions")
        if scores.get("fire", 0) > 0.5:
            factors.append("High fire risk based on weather conditions")
        if scores.get("storm", 0) > 0.5:
            factors.append("High storm risk based on wind conditions")
        
        return list(set(factors))  # Remove duplicates
    
    def _get_recommendations(self, overall_score: float, location_data: Dict, scores: Dict) -> List[str]:
        """Get recommendations based on risk level"""
        recommendations = []
        
        # Overall risk recommendations
        if overall_score >= 0.7:
            recommendations.extend([
                "⚠️ IMMEDIATE: Implement emergency preparedness plan",
                "⚠️ IMMEDIATE: Review evacuation routes and shelters",
                "⚠️ IMMEDIATE: Strengthen critical infrastructure",
                "⚠️ IMMEDIATE: Activate early warning systems",
                "⚠️ IMMEDIATE: Coordinate with local emergency services"
            ])
        elif overall_score >= 0.5:
            recommendations.extend([
                "🔴 Review and update emergency response plans",
                "🔴 Monitor weather alerts and forecasts closely",
                "🔴 Conduct community awareness programs",
                "🔴 Assess infrastructure vulnerabilities"
            ])
        elif overall_score >= 0.3:
            recommendations.extend([
                "🟡 Regular monitoring and data collection",
                "🟡 Maintain emergency supplies and equipment",
                "🟡 Update risk assessments annually",
                "🟡 Train community response teams"
            ])
        else:
            recommendations.extend([
                "✅ Continue regular monitoring",
                "✅ Maintain preparedness levels",
                "✅ Document risk factors and changes"
            ])
        
        # Specific hazard recommendations
        if scores.get("flood", 0) > 0.5:
            recommendations.extend([
                "🌊 Install flood barriers and pump systems",
                "🌊 Clear drainage systems regularly",
                "🌊 Raise electrical equipment above flood levels"
            ])
        elif scores.get("flood", 0) > 0.3:
            recommendations.extend([
                "🌊 Review flood insurance coverage",
                "🌊 Maintain drainage systems"
            ])
        
        if scores.get("fire", 0) > 0.5:
            recommendations.extend([
                "🔥 Create defensible space around structures",
                "🔥 Use fire-resistant building materials",
                "🔥 Maintain emergency water supply"
            ])
        
        if scores.get("storm", 0) > 0.5:
            recommendations.extend([
                "🌀 Secure loose objects and structures",
                "🌀 Install storm shutters",
                "🌀 Develop communication plan"
            ])
        
        if scores.get("earthquake", 0) > 0.5:
            recommendations.extend([
                "🏗️ Retrofitting of older buildings",
                "🏗️ Secure heavy furniture and fixtures",
                "🏗️ Develop earthquake emergency kits"
            ])
        
        if scores.get("drought", 0) > 0.5:
            recommendations.extend([
                "💧 Implement water conservation measures",
                "💧 Develop drought-resistant landscaping",
                "💧 Plan for water storage and recycling"
            ])
        
        # Location-specific recommendations
        if location_data.get("coastal") == "yes":
            recommendations.append("🌊 Sea level rise monitoring and adaptation planning")
        
        if location_data.get("avg_annual_rainfall_mm", 0) > 1500:
            recommendations.append("🌊 Flood-proof infrastructure design needed")
        
        if location_data.get("climate") in ["Arid", "Semi-arid", "Desert"]:
            recommendations.append("💧 Water scarcity management plan needed")
        
        # Remove duplicates while preserving order
        seen = set()
        unique_recommendations = []
        for rec in recommendations:
            if rec not in seen:
                seen.add(rec)
                unique_recommendations.append(rec)
        
        return unique_recommendations[:10]  # Return top 10 unique recommendations