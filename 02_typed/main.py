from sources import OpenMeteoSource, WeatherSource
from weather import DisplayOptions, Unit, format_weather


def _read_unit() -> Unit:
    while True:
        scale = input("Шкала температуры (C/F, Enter — C): ").strip().upper()
        if scale in ("", "C", "С"):
            return "C"
        if scale == "F":
            return "F"
        print("Введите C или F.")


def _read_humidity_choice() -> bool:
    while True:
        answer = input("Показать влажность? (д/н, Enter — да): ").strip().lower()
        if answer in ("", "д", "да", "y", "yes"):
            return True
        if answer in ("н", "нет", "n", "no"):
            return False
        print("Введите «д» или «н».")


def _read_options() -> DisplayOptions:
    return DisplayOptions(
        unit=_read_unit(),
        show_humidity=_read_humidity_choice(),
    )


def main(source: WeatherSource) -> None:
    options = _read_options()
    # Демо 1. Передали город методу без параметров.
    # weather = source.get_current("Якутск")
    weather = source.get_current()
    print(format_weather(weather, options))


if __name__ == "__main__":
    main(OpenMeteoSource())
