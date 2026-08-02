import requests

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = "YOUR_API_KEY"


def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code == 200:
            return response.json()

        elif response.status_code == 404:
            print("❌ City not found.")
            return None

        elif response.status_code == 401:
            print("❌ Invalid API key.")
            return None

        else:
            print(f"❌ Error: {response.status_code}")
            return None

    except requests.exceptions.ConnectionError:
        print("❌ No Internet connection.")

    except requests.exceptions.Timeout:
        print("❌ Request timed out.")

    except requests.exceptions.RequestException as error:
        print(f"❌ {error}")

    return None


def display_weather(data):
    print("\n" + "=" * 40)
    print(f"📍 City        : {data['name']}")
    print(f"🌡 Temperature : {data['main']['temp']} °C")
    print(f"🤗 Feels Like  : {data['main']['feels_like']} °C")
    print(f"💧 Humidity    : {data['main']['humidity']}%")
    print(f"🌥 Weather     : {data['weather'][0]['description'].title()}")
    print(f"🌬 Wind Speed  : {data['wind']['speed']} m/s")
    print(f"🔽 Pressure    : {data['main']['pressure']} hPa")
    print("=" * 40)


def main():
    print("========== Weather Application ==========")
    print("Type 'exit' to quit.\n")

    while True:
        city = input("Enter city name: ").strip()

        if city.lower() == "exit":
            print("👋 Thank you for using Weather Application.")
            break

        if city == "":
            print("⚠ Please enter a city name.\n")
            continue

        weather = get_weather(city)

        if weather:
            display_weather(weather)

        print()


if __name__ == "__main__":
    main()
