# === Stage 41: Цветной вывод ===
# Project: SoilTests
import os

ANSI_RESET = "\033[0m"
ANSI_BOLD = "\033[1m"
ANSI_COLORS = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "gray": "\033[90m",
    "white": "\033[37m",
}


def color_enabled() -> bool:
    return os.environ.get("NO_COLOR") is None


def paint(text: str, color: str) -> str:
    if not color_enabled() or color not in ANSI_COLORS:
        return text
    return f"{ANSI_COLORS[color]}{text}{ANSI_RESET}"


def paint_section(title: str, color: str) -> str:
    return paint(f"{ANSI_BOLD}{title} {ANSI_RESET}", color)


def paint_value(label: str, value: str, color: str) -> str:
    return f"{paint(label, 'gray')} {paint(value, color)}"


def paint_number(value: float, color: str) -> str:
    return paint_value(str(value), color)


def paint_status(value: float, color: str) -> str:
    if value < 5.5:
        return paint_value(str(value), "green")
    if value < 6.5:
        return paint_value(str(value), "yellow")
    return paint_value(str(value), "red")


def paint_fertilizer(name: str, amount: str, color: str) -> str:
    return paint_value(f"{name}: {amount}", color)


def color_for_ph(value: float) -> str:
    if value < 5.5:
        return "green"
    if value < 6.5:
        return "yellow"
    return "red"


def print_soil_report(
    name: str,
    area: float,
    soil_type: str,
    ph: float,
    nitrogen: str,
    phosphorus: str,
    potassium: str,
) -> None:
    print(paint_section("SOIL TEST REPORT", "cyan"))
    print(paint_value("Plot", name, "white"))
    print(paint_value("Area", f"{area} ha", "white"))
    print(paint_value("Soil type", soil_type, "white"))
    print(paint_value("pH", paint_status(ph, color_for_ph(ph)), color_for_ph(ph)))
    print(paint_fertilizer("Nitrogen", nitrogen, "blue"))
    print(paint_fertilizer("Phosphorus", phosphorus, "blue"))
    print(paint_fertilizer("Potassium", potassium, "blue"))
    print()
