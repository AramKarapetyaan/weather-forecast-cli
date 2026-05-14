from weather import (
    get_weather,
    get_forecast
)

from ui import (
    display_weather,
    display_error,
    display_forecast
)

from cache_manager import (
    get_cached_weather,
    cache_weather
)

from rich.console import Console

console = Console()


# ----------------------------
# UNIT SELECTION
# ----------------------------
def choose_units():
    while True:
        unit = input("Choose temperature unit (C/F): ").strip().upper()

        if unit == "C":
            return "metric", "C"

        elif unit == "F":
            return "imperial", "F"

        else:
            display_error("Please enter only C or F.")


# ----------------------------
# LOCATION INPUT (NEW LOGIC)
# ----------------------------
def get_location_input():
    mode = input("Search by City or ZIP? (c/z): ").strip().lower()

    if mode == "c":
        city = input("Enter city name: ").strip()

        if not city:
            display_error("City cannot be empty.")
            return None

        return city

    elif mode == "z":
        country = input("Enter country code (e.g. AM, US, GB): ").strip().upper()
        zip_code = input("Enter ZIP code: ").strip()

        if not country or not zip_code:
            display_error("ZIP code and country are required.")
            return None

        return f"{zip_code},{country}"

    else:
        display_error("Invalid option. Use 'c' or 'z'.")
        return None


# ----------------------------
# MAIN
# ----------------------------
def main():
    console.print(
        "[bold blue]=== Weather Forecast App ===[/bold blue]\n"
    )

    location = get_location_input()

    if not location:
        return

    units, symbol = choose_units()

    # ----------------------------
    # CACHE
    # ----------------------------
    cached_data = get_cached_weather(location)

    if cached_data:
        console.print(
            "[bold yellow]Using cached weather data...[/bold yellow]"
        )

        actual_city = cached_data.get("name", location)
        display_weather(cached_data, actual_city, symbol)

    else:
        with console.status(
            "[bold green]Fetching weather data...[/bold green]"
        ):
            weather_data = get_weather(location, units)

        if weather_data and "error" not in weather_data:
            cache_weather(location, weather_data)

            actual_city = weather_data.get("name", location)

            display_weather(weather_data, actual_city, symbol)

        else:
            display_error("Failed to fetch weather data.")
            return

    # ----------------------------
    # FORECAST
    # ----------------------------
    with console.status(
        "[bold green]Fetching 5-day forecast...[/bold green]"
    ):
        forecast_data = get_forecast(location, units)

    if forecast_data:
        display_forecast(forecast_data, symbol)

    else:
        display_error("Failed to fetch forecast data.")


if __name__ == "__main__":
    main()