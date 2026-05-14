# Weather Forecast CLI Application

A simple and user-friendly command-line weather forecast application built with Python.

The application allows users to search weather information by:
- City name
- ZIP/postal code with country code

Users can also:
- View current weather conditions
- View a 5-day weather forecast
- Choose temperature units (Celsius or Fahrenheit)
- Use cached weather data to reduce API requests

---

# Features

- Current weather information
- 5-day forecast
- Celsius/Fahrenheit support
- City search
- ZIP code search
- Country-aware ZIP lookup
- Rich terminal UI with colors and icons
- Weather icons
- Error handling
- Local caching system
- Modular project structure

---

# Technologies Used

- Python 3
- OpenWeatherMap API
- Requests
- Rich

---

# Project Structure

```text
weather_app/
│
├── main.py
├── weather.py
├── ui.py
├── cache_manager.py
├── config.py
│
├── cache/
│   └── weather_cache.json
│
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
```

---

# Installation

## 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
cd weather_app
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create `.env` File

Create a file named `.env`

Example:

```env
API_KEY=your_openweathermap_api_key
```

---

# How to Get OpenWeatherMap API Key

1. Create an account at:
https://openweathermap.org/

2. Generate a free API key.

3. Copy the API key into the `.env` file.

---

# Run the Application

```bash
python main.py
```

---

# Usage Examples

## Search by City

```text
Search by City or ZIP? (c/z): c
Enter city name: Yerevan
Choose temperature unit (C/F): C
```

---

## Search by ZIP Code

```text
Search by City or ZIP? (c/z): z
Enter country code (e.g. AM, US, GB): US
Enter ZIP code: 10001
Choose temperature unit (C/F): F
```

---

# Example Output

```text
=== Weather Forecast App ===

Weather in Yerevan

Temperature : 🌤 22°C
Humidity    : 💧 45%
Weather     : ☀️ Clear Sky
Wind Speed  : 🍃 2.1 m/s
```

---

# Weather Icons

The application includes visual weather icons for:
- Clear sky
- Clouds
- Rain
- Snow
- Storm
- Fog
- Temperature levels
- Humidity levels
- Wind strength

---

# Error Handling

The application handles:
- Invalid city names
- Invalid ZIP codes
- Empty input
- API request failures
- Connection problems

---

# Cache System

Previously fetched weather data is stored locally to:
- Reduce API requests
- Improve performance
- Speed up repeated searches

---

# ZIP Code Support

ZIP/postal code support depends on OpenWeatherMap postal database coverage for a specific country.

For Armenian locations, city search is recommended for the most reliable results.

---

# Future Improvements

Possible future enhancements:
- GUI version
- Hourly forecast
- Weather charts
- Auto location detection
- Multi-language support
- Weather notifications

---

# Author

Aram Karapetyan
