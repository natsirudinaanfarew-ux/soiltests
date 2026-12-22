# === Stage 59: Тесты граничных случаев ===
# Project: SoilTests
def is_valid_date(date_str):
    if not isinstance(date_str, str):
        return False
    date_str = date_str.strip()
    if not date_str:
        return False
    parts = date_str.split("-")
    if len(parts) != 3:
        return False
    year, month, day = parts
    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        return False
    month = int(month)
    day = int(day)
    if month < 1 or month > 12:
        return False
    if day < 1 or day > 31:
        return False
    return True


def is_empty_value(value):
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip() == ""
    return False


def is_too_long(value, max_length=1000):
    if not isinstance(value, str):
        return False
    return len(value) > max_length


def is_valid_area(area):
    if not isinstance(area, (int, float)):
        return False
    return area > 0


def is_valid_name(name):
    if not isinstance(name, str):
        return False
    if is_empty_value(name):
        return False
    return not is_too_long(name)


def is_valid_soil_type(soil_type):
    if not isinstance(soil_type, str):
        return False
    if is_empty_value(soil_type):
        return False
    return not is_too_long(soil_type)


def is_valid_fertilizer_name(name):
    if not isinstance(name, str):
        return False
    if is_empty_value(name):
        return False
    return not is_too_long(name)


def is_valid_fertilizer_amount(amount):
    if not isinstance(amount, (int, float)):
        return False
    return amount > 0


def is_valid_ph_level(ph):
    if not isinstance(ph, (int, float)):
        return False
    return 0.0 <= ph <= 14.0


def is_valid_sample_id(sample_id):
    if not isinstance(sample_id, str):
        return False
    if is_empty_value(sample_id):
        return False
    return not is_too_long(sample_id)


def is_valid_sample_name(name):
    if not isinstance(name, str):
        return False
    if is_empty_value(name):
        return False
    return not is_too_long(name)
