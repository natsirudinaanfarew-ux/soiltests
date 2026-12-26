# === Stage 65: Генератор демо-данных ===
# Project: SoilTests
import random
from datetime import date, timedelta

SOIL_TYPES = ["clay", "sandy", "loamy", "peaty", "chalky"]

def generate_soil_tests(count, seed, start_date=None):
    """Generate a large set of demonstration soil test records."""
    rng = random.Random(seed)
    if start_date is None:
        start_date = date(2023, 1, 1)
    records = []
    for i in range(count):
        plot_name = "Plot_" + str(rng.randint(1, 9999))
        area = round(rng.uniform(0.1, 50.0), 2)
        soil_type = rng.choice(SOIL_TYPES)
        days_offset = rng.randint(0, 365)
        sample_date = start_date + timedelta(days=days_offset)
        ph = round(rng.uniform(4.0, 8.5), 1)
        moisture = round(rng.uniform(10.0, 60.0), 1)
        nitrogen = round(rng.uniform(10.0, 200.0), 1)
        potassium = round(rng.uniform(20.0, 400.0), 1)
        records.append({
            "plot_name": plot_name,
            "area": area,
            "soil_type": soil_type,
            "sample_date": sample_date,
            "ph": ph,
            "moisture": moisture,
            "nitrogen": nitrogen,
            "potassium": potassium,
        })
    return records

def generate_soil_tests_as_objects(count, seed, start_date=None):
    """Generate demonstration data as plot and sample objects."""
    rng = random.Random(seed)
    if start_date is None:
        start_date = date(2023, 1, 1)
    plots = {}
    for i in range(count):
        plot_name = "Plot_" + str(rng.randint(1, 9999))
        area = round(rng.uniform(0.1, 50.0), 2)
        soil_type = rng.choice(SOIL_TYPES)
        plots[plot_name] = {
            "name": plot_name,
            "area": area,
            "soil_type": soil_type,
            "samples": [],
        }
    for i in range(count):
        plot_name = "Plot_" + str(rng.randint(1, 9999))
        days_offset = rng.randint(0, 365)
        sample_date = start_date + timedelta(days=days_offset)
        ph = round(rng.uniform(4.0, 8.5), 1)
        moisture = round(rng.uniform(10.0, 60.0), 1)
        nitrogen = round(rng.uniform(10.0, 200.0), 1)
        potassium = round(rng.uniform(20.0, 400.0), 1)
        plots[plot_name]["samples"].append({
            "date": sample_date,
            "ph": ph,
            "moisture": moisture,
            "nitrogen": nitrogen,
            "potassium": potassium,
        })
    return list(plots.values())
