# === Stage 42: Настройки приложения ===
# Project: SoilTests
DEFAULT_APP_CONFIG = {
    "app_name": "SoilTests",
    "max_area_hectares": 1000.0,
    "min_area_hectares": 0.01,
    "default_soil_type": "loam",
    "valid_soil_types": ["sandy", "clay", "loam", "peat"],
    "default_ph": 7.0,
    "ph_min": 3.0,
    "ph_max": 14.0,
    "max_samples_per_field": 100,
    "default_max_samples": 100,
}


def _validate_soil_type(value, valid_soil_types):
    if value in valid_soil_types:
        return value
    return DEFAULT_APP_CONFIG["default_soil_type"]


def validate_area(area, min_area, max_area):
    try:
        area = float(area)
    except (TypeError, ValueError):
        return DEFAULT_APP_CONFIG["min_area_hectares"]
    if area < min_area:
        return min_area
    if area > max_area:
        return max_area
    return area


def validate_ph(value, ph_min, ph_max):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return DEFAULT_APP_CONFIG["default_ph"]
    if value < ph_min:
        return ph_min
    if value > ph_max:
        return ph_max
    return value


def validate_sample_count(count, max_samples):
    try:
        count = int(count)
    except (TypeError, ValueError):
        return DEFAULT_APP_CONFIG["default_max_samples"]
    if count < 0:
        return 0
    if count > max_samples:
        return max_samples
    return count


def build_app_config():
    config = dict(DEFAULT_APP_CONFIG)
    config["default_soil_type"] = _validate_soil_type(
        config["default_soil_type"], config["valid_soil_types"]
    )
    config["min_area_hectares"] = validate_area(
        config["min_area_hectares"],
        config["min_area_hectares"],
        config["max_area_hectares"],
    )
    config["max_area_hectares"] = validate_area(
        config["max_area_hectares"],
        config["min_area_hectares"],
        config["max_area_hectares"],
    )
    config["default_ph"] = validate_ph(
        config["default_ph"], config["ph_min"], config["ph_max"]
    )
    config["default_max_samples"] = validate_sample_count(
        config["default_max_samples"], config["default_max_samples"]
    )
    return config


if __name__ == "__main__":
    app_config = build_app_config()
    print("App config:", app_config)
    print("Valid soil types:", app_config["valid_soil_types"])
    print("Default soil type:", app_config["default_soil_type"])
    print("Default PH:", app_config["default_ph"])
    print("Max samples per field:", app_config["default_max_samples"])
