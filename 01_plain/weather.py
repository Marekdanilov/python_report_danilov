def _format_temperature(celsius, unit):
    value = celsius * 1.8 + 32 if unit == "F" else celsius
    # Демо 3. Приписываем единицу измерения к числу через плюс.
    #value = value + " °" + unit
    return f"{value:.1f} °{unit}"


def format_weather(weather, options):
    rows = [
        ("Температура", _format_temperature(weather["temperature"], options[0])),
        ("Ощущается как", _format_temperature(weather["feels_like"], options[0])),
    ]
    if options[1]:
        rows.append(("Влажность", f"{weather['humidity']} %"))
    rows.append(("Ветер", f"{weather['wind_speed']:.1f} км/ч"))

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
