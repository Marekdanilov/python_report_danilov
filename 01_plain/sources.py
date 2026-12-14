import json
from urllib.request import urlopen

YAKUTSK_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=62.03&longitude=129.73"
    "&current=temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m"
    "&temperature_unit=celsius&wind_speed_unit=kmh"
)


def _parse_weather(current):
    # Демо 2. Повторно разбираем JSON, хотя уже получили словарь.
    # current = json.loads(current)
    return {
        "temperature": float(current["temperature_2m"]),
        "feels_like": float(current["apparent_temperature"]),
        "humidity": int(current["relative_humidity_2m"]),
        "wind_speed": float(current["wind_speed_10m"]),
    }


class OpenMeteoSource:
    def get_current(self):
        with urlopen(YAKUTSK_URL, timeout=5) as response:
            current = json.load(response)["current"]
        return _parse_weather(current)
