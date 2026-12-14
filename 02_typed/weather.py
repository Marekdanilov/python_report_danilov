from dataclasses import dataclass
from typing import Literal, NamedTuple

Unit = Literal["C", "F"]


class DisplayOptions(NamedTuple):
    unit: Unit
    show_humidity: bool


@dataclass(frozen=True)
class Weather:
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float


def _format_temperature(celsius: float, unit: Unit) -> str:
    value = celsius * 1.8 + 32 if unit == "F" else celsius
    # Демо 3. Приписываем единицу измерения к числу через плюс.
    #value = value + " °" + unit
    return f"{value:.1f} °{unit}"


def format_weather(weather: Weather, options: DisplayOptions) -> str:
    rows = [
        ("Температура", _format_temperature(weather.temperature, options.unit)),
        ("Ощущается как", _format_temperature(weather.feels_like, options.unit)),
    ]
    if options.show_humidity:
        rows.append(("Влажность", f"{weather.humidity} %"))
    rows.append(("Ветер", f"{weather.wind_speed:.1f} км/ч"))

    details = "\n".join(f"│ {label:<15} {value:>15} │" for label, value in rows)
    border = "─" * 33
    return (
        f"╭{border}╮\n"
        f"│{'ПОГОДА · ЯКУТСК':^33}│\n"
        f"├{border}┤\n"
        f"{details}\n"
        f"├{border}┤\n"
        f"│{'https://open-meteo.com':^33}│\n"
        f"╰{border}╯"
    )
