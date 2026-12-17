# === Stage 53: Пошаговый ввод ===
# Project: SoilTests
from datetime import date


def prompt_nonempty(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def prompt_float(prompt_text):
    while True:
        raw = input(prompt_text).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def prompt_date(prompt_text):
    while True:
        raw = input(prompt_text).strip()
        try:
            return date.fromisoformat(raw)
        except ValueError:
            print("Please enter a date as YYYY-MM-DD.")


def prompt_positive_float(prompt_text):
    while True:
        value = prompt_float(prompt_text)
        if value > 0:
            return value
        print("Please enter a positive number.")


def prompt_choice(prompt_text, choices):
    while True:
        print(prompt_text)
        for index, option in enumerate(choices, start=1):
            print(f"  {index}. {option}")
        raw = input("Select an option number: ").strip()
        if raw.isdigit():
            index = int(raw)
            if 1 <= index <= len(choices):
                return choices[index - 1]
        print("Please enter a valid option number.")


def prompt_soil_type(prompt_text):
    return prompt_choice(
        prompt_text,
        ["Chernozem", "Chestnut soil", "Podzolic soil", "Peatland", "Sandy soil"],
    )


def create_plot():
    print("New plot: enter the details.")
    name = prompt_nonempty("Plot name: ")
    area = prompt_positive_float("Area (hectares): ")
    soil_type = prompt_soil_type("Soil type: ")
    sample_date = prompt_date("Sample date (YYYY-MM-DD): ")
    return {
        "name": name,
        "area": area,
        "soil_type": soil_type,
        "sample_date": sample_date,
    }
