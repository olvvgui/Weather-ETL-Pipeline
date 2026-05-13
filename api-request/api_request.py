import os
import requests
from dotenv import load_dotenv




def fetch_data():
    
    load_dotenv()
    api_key = os.getenv("WEATHERSTACK_API_KEY")
    
    city = "Goiania"
    api_url = "http://api.weatherstack.com/current"
    params = {"access_key": api_key, "query": city}
    
    try:
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        print("API request received sucessfully!")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred {e}")
        raise


def mock_fetch_data():
    mock = {
        "request": {
            "type": "City",
            "query": "Rio De Janeiro, Brazil",
            "language": "en",
            "unit": "m",
        },
        "location": {
            "name": "Rio De Janeiro",
            "country": "Brazil",
            "region": "Rio de Janeiro",
            "lat": "-22.900",
            "lon": "-43.233",
            "timezone_id": "America/Sao_Paulo",
            "localtime": "2026-05-12 10:43",
            "localtime_epoch": 1778582580,
            "utc_offset": "-3.0",
        },
        "current": {
            "observation_time": "01:43 PM",
            "temperature": 22,
            "weather_code": 113,
            "weather_icons": [
                "https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0001_sunny.png"
            ],
            "weather_descriptions": ["Sunny"],
            "astro": {
                "sunrise": "06:17 AM",
                "sunset": "05:21 PM",
                "moonrise": "01:46 AM",
                "moonset": "02:13 PM",
                "moon_phase": "Waning Crescent",
                "moon_illumination": 29,
            },
            "air_quality": {
                "co": "159.85",
                "no2": "6.65",
                "o3": "147",
                "so2": "11.45",
                "pm2_5": "22.65",
                "pm10": "28.35",
                "us-epa-index": "2",
                "gb-defra-index": "2",
            },
            "wind_speed": 6,
            "wind_degree": 162,
            "wind_dir": "SSE",
            "pressure": 1022,
            "precip": 0,
            "humidity": 69,
            "cloudcover": 25,
            "feelslike": 24,
            "uv_index": 5,
            "visibility": 10,
            "is_day": "yes",
        },
    }
    return mock
