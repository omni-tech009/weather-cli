# 🌦️ Weather CLI

A command-line weather application built with Python that fetches real-time weather information using the OpenWeatherMap API.

## Features

- Search weather by city
- Display current temperature
- Display "feels like" temperature
- Show humidity
- Show weather description
- Show wind speed
- Show atmospheric pressure
- Handles invalid city names
- Handles invalid API keys
- Handles internet connection errors
- Handles request timeouts
- Search multiple cities without restarting the program

## Technologies Used

- Python 3
- Requests
- OpenWeatherMap API

## Installation

Clone the repository:

```bash
git clone https://github.com/omni-tech009/weather-cli.git
cd weather-cli
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Open `main.py`
2. Replace:

```python
API_KEY = "YOUR_API_KEY"
```

with your own API key from OpenWeatherMap.

3. Run:

```bash
python main.py
```

## Project Structure

```
weather-cli/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Example Output

```
========== Weather Application ==========

Enter city name: Chennai

========================================
📍 City        : Chennai
🌡 Temperature : 31 °C
🤗 Feels Like  : 35 °C
💧 Humidity    : 74%
🌥 Weather     : Broken Clouds
🌬 Wind Speed  : 5.2 m/s
🔽 Pressure    : 1008 hPa
========================================
```

## Author

GitHub: https://github.com/omni-tech009
