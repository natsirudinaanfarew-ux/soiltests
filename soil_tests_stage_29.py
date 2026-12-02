# === Stage 29: Экспорт в JSON ===
# Project: SoilTests
import json


def build_soil_test_payload(plot_title, area_hectares, soil_type,
                           sample_date, ph, nitrogen, phosphorus,
                           potassium, humidity):
    """Assemble a soil-test record from its component values."""
    return {
        "plot_title": plot_title,
        "area_hectares": area_hectares,
        "soil_type": soil_type,
        "sample_date": sample_date,
        "ph": ph,
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,
        "humidity": humidity,
    }


def serialize_soil_tests(records):
    """Serialize a list of soil-test records to an indented JSON string."""
    if not records:
        return json.dumps({}, indent=4)

    normalized = []
    for record in records:
        normalized.append({
            "plot_title": str(record["plot_title"]),
            "area_hectares": float(record["area_hectares"]),
            "soil_type": str(record["soil_type"]),
            "sample_date": str(record["sample_date"]),
            "ph": float(record["ph"]),
            "nitrogen": float(record["nitrogen"]),
            "phosphorus": float(record["phosphorus"]),
            "potassium": float(record["potassium"]),
            "humidity": float(record["humidity"]),
        })

    normalized.sort(
        key=lambda item: (
            item["plot_title"].lower(),
            item["sample_date"],
            item["area_hectares"],
        )
    )

    return json.dumps(normalized, indent=4, sort_keys=True)


def render_fertilizer_recommendation(records):
    """Render a JSON object mapping each plot to a fertilizer recommendation."""
    recommendations = {}
    for record in records:
        plot_title = record["plot_title"]
        ph = float(record["ph"])
        nitrogen = float(record["nitrogen"])

        if ph < 5.5:
            recommendation = {
                "ph_adjustment": "apply_lime",
                "nitrogen": "add_nitrogen",
                "phosphorus": "add_phosphorus",
                "potassium": "add_potassium",
            }
        else:
            recommendation = {
                "ph_adjustment": "no_action",
                "nitrogen": "add_nitrogen" if nitrogen < 20 else "no_action",
                "phosphorus": "add_phosphorus" if nitrogen < 20 else "no_action",
                "potassium": "add_potassium" if nitrogen < 20 else "no_action",
            }

        recommendations[plot_title] = recommendation

    return json.dumps(recommendations, indent=4, sort_keys=True)
