import requests
import os


API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def parse_weather(data):
    return {
        "description": data["weather"][0]["description"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "wind_speed": data["wind"]["speed"],
        "timezone": data["timezone"]
    }



def get_weather_by_city(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ru",
    }

    try:
        r = requests.get(BASE_URL, params=params, timeout=5)
    except Exception:
        raise Exception("Не удалось подключиться к API")

    if r.status_code == 404:
        raise Exception("Город не найден")
    if r.status_code != 200:
        raise Exception("Не удалось подключиться к API")

    return parse_weather(r.json())


def get_weather_by_coords(lat, lon):
    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ru",
    }

    try:
        r = requests.get(BASE_URL, params=params, timeout=5)
    except Exception:
        raise Exception("Не удалось подключиться к API")

    if r.status_code != 200:
        raise Exception("Не удалось подключиться к API")

    return parse_weather(r.json())
