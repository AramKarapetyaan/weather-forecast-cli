import json
import time
from pathlib import Path

CACHE_FILE = Path("cache/weather_cache.json")

CACHE_DURATION = 600  # 10 minutes


def load_cache():
    try:
        with open(CACHE_FILE, "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_cache(cache_data):
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CACHE_FILE, "w") as file:
        json.dump(cache_data, file, indent=4)


def get_cached_weather(city):
    cache = load_cache()

    city_key = city.lower()

    if city_key in cache:
        cached_entry = cache[city_key]

        timestamp = cached_entry["timestamp"]

        current_time = time.time()

        if current_time - timestamp < CACHE_DURATION:
            return cached_entry["data"]

    return None


def cache_weather(city, data):
    cache = load_cache()

    city_key = city.lower()

    cache[city_key] = {
        "timestamp": time.time(),
        "data": data
    }

    save_cache(cache)