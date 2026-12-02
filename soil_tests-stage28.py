# === Stage 28: Сериализация ===
# Project: SoilTests
FORMAT_VERSION = 1


def to_dict(sample):
    return {
        "format_version": FORMAT_VERSION,
        "id": sample["id"],
        "plot_id": sample["plot_id"],
        "title": sample["title"],
        "collected_at": sample["collected_at"],
        "pH": sample["ph"],
        "moisture": sample["moisture"],
        "nitrogen": sample["nitrogen"],
        "phosphorus": sample["phosphorus"],
        "potassium": sample["potassium"],
    }


def to_dict_plot(plot):
    return {
        "format_version": FORMAT_VERSION,
        "id": plot["id"],
        "name": plot["name"],
        "area": plot["area"],
        "soil_type": plot["soil_type"],
        "sample_date": plot["sample_date"],
    }


def from_dict(data):
    if data.get("format_version") != FORMAT_VERSION:
        raise ValueError(f"Unsupported format version: {data.get('format_version')}")
    return {
        "id": data["id"],
        "plot_id": data["plot_id"],
        "title": data["title"],
        "collected_at": data["collected_at"],
        "pH": data["pH"],
        "moisture": data["moisture"],
        "nitrogen": data["nitrogen"],
        "phosphorus": data["phosphorus"],
        "potassium": data["potassium"],
    }


def from_dict_plot(data):
    if data.get("format_version") != FORMAT_VERSION:
        raise ValueError(f"Unsupported format version: {data.get('format_version')}")
    return {
        "id": data["id"],
        "name": data["name"],
        "area": data["area"],
        "soil_type": data["soil_type"],
        "sample_date": data["sample_date"],
    }
