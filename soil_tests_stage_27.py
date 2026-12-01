# === Stage 27: Рекомендации ===
# Project: SoilTests
import datetime


def recommend_next_action(site, samples):
    """Return a suggestion for what to do with a soil site based on its samples.

    Parameters
    ----------
    site : dict
        Site record with keys: title, area, soil_type, sample_date (str or None).
    samples : list of dict
        Sample records. Each sample has: id, ph, nitrogen (g per 100 g),
        potassium (mg per 100 g), phosphorus (mg per 100 g).

    Returns
    -------
    str
        A human-readable recommendation.
    """
    if not samples:
        return "No samples yet. Collect a soil sample first."

    if site.get("sample_date") is None:
        return "No sample date recorded. Enter the date the sample was taken."

    ph_values = [s["ph"] for s in samples]
    nitrogen_values = [s["nitrogen"] for s in samples]
    potassium_values = [s["potassium"] for s in samples]
    phosphorus_values = [s["phosphorus"] for s in samples]

    avg_ph = sum(ph_values) / len(ph_values)
    avg_nitrogen = sum(nitrogen_values) / len(nitrogen_values)
    avg_potassium = sum(potassium_values) / len(potassium_values)
    avg_phosphorus = sum(phosphorus_values) / len(phosphorus_values)

    ph_recommendation = _recommend_ph(avg_ph)
    nitrogen_recommendation = _recommend_nutrient(avg_nitrogen, "Nitrogen")
    potassium_recommendation = _recommend_nutrient(avg_potassium, "Potassium")
    phosphorus_recommendation = _recommend_nutrient(avg_phosphorus, "Phosphorus")

    parts = [ph_recommendation]
    parts.append(nitrogen_recommendation)
    parts.append(potassium_recommendation)
    parts.append(phosphorus_recommendation)

    return "Recommended next actions:\n" + "\n".join(parts)


def _recommend_ph(ph):
    if ph < 5.5:
        return "Soil is too acidic (pH {:.2f}). Add lime to raise pH.".format(ph)
    if ph > 7.5:
        return "Soil is too alkaline (pH {:.2f}). Add sulfur to lower pH.".format(ph)
    return "Soil pH {:.2f} is within the healthy range (6.5-7.5).".format(ph)


def _recommend_nutrient(value, name):
    if value < 20:
        return "Low {}: apply {} fertilizer.".format(name, name.lower())
    if value > 60:
        return "High {}: reduce {} application.".format(name, name.lower())
    return "Adequate {} levels. No additional {} needed.".format(name, name.lower())
