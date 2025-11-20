import requests

def get_weather_from_api(city):
    """Pobiera aktualną pogodę z zewnętrznego API (Open-Meteo)."""
    url = f"https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true"
    response = requests.get(url)
    data = response.json()
    condition = data["current_weather"]["weathercode"]
    # Zakładamy: kody < 50 = deszcz
    return "rainy" if condition < 50 else "sunny"

def should_take_umbrella(city):
    """Zwraca True, jeśli zapowiada się deszcz."""
    weather = get_weather_from_api(city)
    return weather == "rainy"
