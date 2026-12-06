# === Stage 34: Загрузка из файла ===
# Project: SoilTests
import json
import os


def load_state(path):
    """Load the SoilTests state from a JSON file.

    Returns a dictionary with the keys 'plots' (a list of plot dicts) and
    'soil_tests' (a list of test dicts).

    Raises:
        FileNotFoundError: if the file does not exist.
        ValueError: if the file is missing or has an invalid structure.
    """
    if not os.path.exists(path):
        raise FileNotFoundError("State file not found: {}".format(path))

    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, OSError) as error:
        raise ValueError("State file is damaged: {}".format(error))

    if not isinstance(data, dict):
        raise ValueError("State file has an invalid structure.")

    plots = data.get("plots")
    soil_tests = data.get("soil_tests")

    if not isinstance(plots, list) or not isinstance(soil_tests, list):
        raise ValueError("State file has an invalid structure.")

    return {"plots": plots, "soil_tests": soil_tests}
