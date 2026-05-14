import requests
from requests.exceptions import RequestException

from config import (
    API_KEY,
    BASE_URL,
    FORECAST_URL
)


# ----------------------------
# CURRENT WEATHER
# ----------------------------
def get_weather(location, units="metric"):
    try:
        # ZIP MODE: "zip,country"
        if "," in location:
            zip_code, country = location.split(",")

            params = {
                "zip": f"{zip_code},{country}",
                "appid": API_KEY,
                "units": units
            }

        # CITY MODE
        else:
            params = {
                "q": location,
                "appid": API_KEY,
                "units": units
            }

        response = requests.get(
            BASE_URL,
            params=params,
            timeout=5
        )

        response.raise_for_status()

        return response.json()

    except RequestException:
        return {"error": "API request failed"}


# ----------------------------
# FORECAST
# ----------------------------
def get_forecast(location, units="metric"):
    try:
        # ZIP MODE
        if "," in location:
            zip_code, country = location.split(",")

            params = {
                "zip": f"{zip_code},{country}",
                "appid": API_KEY,
                "units": units
            }

        # CITY MODE
        else:
            params = {
                "q": location,
                "appid": API_KEY,
                "units": units
            }

        response = requests.get(
            FORECAST_URL,
            params=params,
            timeout=5
        )

        response.raise_for_status()

        data = response.json()

        return simplify_forecast(data)

    except RequestException:
        return {"error": "API request failed"}


# ----------------------------
# FORECAST PROCESSING
# ----------------------------
def simplify_forecast(data):
    forecast_list = data["list"]

    daily_forecasts = []
    added_dates = set()

    for item in forecast_list:
        date = item["dt_txt"].split(" ")[0]

        if date not in added_dates:
            added_dates.add(date)

            daily_forecasts.append({
                "date": date,
                "temp": item["main"]["temp"],
                "description": item["weather"][0]["description"]
            })

    return daily_forecasts[:5]