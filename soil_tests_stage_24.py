# === Stage 24: Известкование ===
# Project: SoilTests
from datetime import date


def calculate_lime_requirement(sample):
    """Return the lime amount (kg/ha) to add based on acidity and soil type.

    Parameters
    ----------
    sample : dict
        A soil sample record with the following keys:
        - "ph": float, measured soil pH
        - "soil_type": str, one of the supported soil types
        - "target_ph": float, desired pH after treatment (default 6.5)

    Returns
    -------
    float
        The lime requirement in kg/ha. Always non-negative.
    """
    target_ph = sample.get("target_ph", 6.5)
    ph = sample["ph"]
    soil_type = sample["soil_type"].strip().lower()

    if ph >= target_ph:
        return 0.0

    delta = target_ph - ph

    if soil_type in ("sandy", "sand"):
        factor = 0.5
    elif soil_type in ("clay", "loam", "silt"):
        factor = 1.0
    else:
        factor = 0.75

    requirement = delta * factor * 15.0
    return round(max(requirement, 0.0), 2)
