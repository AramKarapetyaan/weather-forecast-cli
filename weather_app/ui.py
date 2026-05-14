from rich.console import Console
from rich.table import Table

console = Console()

def get_weather_icon(description: str):
    desc = description.lower()

    if "clear" in desc:
        return "☀️ "

    if "cloud" in desc:
        return "☁️ "

    if "rain" in desc:
        return "🌧 "

    if "drizzle" in desc:
        return "🌦 "

    if "thunder" in desc or "storm" in desc:
        return "⛈ "

    if "snow" in desc:
        return "❄️ "

    if "mist" in desc or "fog" in desc or "haze" in desc:
        return "🌫 "

    return "🌡"

def get_temperature_icon(temp):
    if temp <= 0:
        return "❄️"
    elif temp <= 15:
        return "🧥"
    elif temp <= 25:
        return "🌤"
    else:
        return "🔥"


def get_humidity_icon(humidity):
    if humidity < 30:
        return "🏜"
    elif humidity < 60:
        return "💧"
    else:
        return "🌊"


def get_wind_icon(speed):
    if speed < 3:
        return "🍃"
    elif speed < 8:
        return "💨"
    else:
        return "🌪"

def display_weather(data, city, unit_symbol):
    table = Table(
        title=f"Weather in {city}",
        show_header=True,
        header_style="bold cyan"
    )

    table.add_column("Parameter", style="green")
    table.add_column("Value", style="yellow")

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    weather_icon = get_weather_icon(description)
    temp_icon = get_temperature_icon(temperature)
    humidity_icon = get_humidity_icon(humidity)
    wind_icon = get_wind_icon(wind_speed)

    table.add_row(
        "Temperature",
        f"{temp_icon} {temperature}°{unit_symbol}"
    )

    table.add_row(
        "Humidity",
        f"{humidity_icon} {humidity}%"
    )

    table.add_row(
        "Weather",
        f"{weather_icon} {description.title()}"
    )

    table.add_row(
        "Wind Speed",
        f"{wind_icon} {wind_speed} m/s"
    )

    console.print(table)

def display_error(message):
    console.print(f"[bold red]{message}[/bold red]")

def display_forecast(forecast_data, unit_symbol):
    table = Table(
        title="5-Day Forecast",
        show_header=True,
        header_style="bold magenta"
    )

    table.add_column("Date", style="cyan")
    table.add_column("Temperature", style="green")
    table.add_column("Weather", style="yellow")

    for day in forecast_data:
        icon = get_weather_icon(day["description"])

        table.add_row(
            day["date"],
            f'{day["temp"]}°{unit_symbol}',
            f"{icon} {day['description'].title()}"
        )

    console.print(table)