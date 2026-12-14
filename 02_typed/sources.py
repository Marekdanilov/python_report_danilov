import json
from typing import Protocol
from urllib.request import urlopen

from weather import Weather

YAKUTSK_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=62.03&longitude=129.73"
    "&current=temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m"
    "&temperature_unit=celsius&wind_speed_unit=kmh"
)


def _parse_weather(current: dict[str, str | int | float]) -> Weather:
    # Демо 2. Повторно разбираем JSON, хотя уже получили словарь.
    # current = json.loads(current)
    return Weather(
        temperature=float(current["temperature_2m"]),
        feels_like=float(current["apparent_temperature"]),
        humidity=int(current["relative_humidity_2m"]),
        wind_speed=float(current["wind_speed_10m"]),
    )


class WeatherSource(Protocol):
    def get_current(self) -> Weather: ...


class OpenMeteoSource:
    def get_current(self) -> Weather:
        with urlopen(YAKUTSK_URL, timeout=5) as response:
            current = json.load(response)["current"]
        return _parse_weather(current)


# class FileSource:
#     def get_current(self) -> Weather:
#         from pathlib import Path
#
#         path = Path(__file__).parent / "data" / "weather.json"
#         with path.open(encoding="utf-8") as file:
#             current = json.load(file)["current"]
#         return _parse_weather(current)
