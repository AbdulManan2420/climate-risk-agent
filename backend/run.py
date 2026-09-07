from src.api.main import app
import uvicorn
import webbrowser
import threading
import time
import os

def open_browser():
    time.sleep(2)
    try:
        webbrowser.open("http://localhost:8000")
    except:
        pass

def print_banner():
    print("\n" + "="*70)
    print("🌍 CLIMATE RISK AGENT API")
    print("="*70)
    print("\n🤖 Powered by: Pure Logic + Weather API")
    print("❌ No LLM / ChatGPT used")
    print("📊 Real-time weather data from OpenWeather")
    print("\n📍 SUPPORTED LOCATIONS:")
    
    from src.agents.location_knowledge import get_all_locations
    locations = get_all_locations()
    
    # Group by country
    from src.agents.location_knowledge import LOCATION_DATABASE
    countries = {}
    for loc in locations:
        country = LOCATION_DATABASE.get(loc, {}).get("country", "Unknown")
        if country not in countries:
            countries[country] = []
        countries[country].append(loc)
    
    for country, cities in sorted(countries.items()):
        print(f"   🇺🇳 {country}: {', '.join(cities[:5])}{'...' if len(cities) > 5 else ''}")
    
    print("\n" + "="*70)
    print("\n🚀 Server Status:")
    print("   📡 API: http://localhost:8000")
    print("   📚 Docs: http://localhost:8000/docs")
    print("   🔍 Health: http://localhost:8000/health")
    print("\n📝 Example Request:")
    print('   curl -X POST http://localhost:8000/assess \\')
    print('     -H "Content-Type: application/json" \\')
    print('     -d \'{"location": "Karachi"}\'')
    print("\n" + "="*70)
    print("\n🌐 API will open in your browser shortly...")
    print("Press Ctrl+C to stop the server.\n")

if __name__ == "__main__":
    print_banner()
    
    # Open browser after 2 seconds
    threading.Thread(target=open_browser, daemon=True).start()
    
    # Run server
    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )