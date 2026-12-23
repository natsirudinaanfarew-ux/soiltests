# === Stage 61: Проверки на случайных данных ===
# Project: SoilTests
import random

SOIL_TYPES = ["clay", "sandy", "loam", "peat", "chalk"]
FERTILIZER_TYPES = ["nitrogen", "phosphorus", "potassium", "calcium", "magnesium"]

def generate_random_plot(seed):
    """Create a random soil plot with a fixed seed for deterministic testing."""
    random.seed(seed)
    name = "plot_{}".format(random.randint(1000, 9999))
    area = round(random.uniform(0.5, 50.0), 2)
    soil_type = random.choice(SOIL_TYPES)
    sample_date = _generate_sample_date()
    return name, area, soil_type, sample_date

def _generate_sample_date():
    """Return a random ISO date string within the last five years."""
    base = datetime.date(2020, 1, 1)
    offset_days = random.randint(0, 5 * 365)
    sample_date = base + datetime.timedelta(days=offset_days)
    return sample_date.isoformat()

def validate_plot(plot, seed):
    """Validate a random plot against expected soil properties."""
    name, area, soil_type, sample_date = plot
    assert isinstance(name, str) and len(name) > 0, "plot name is invalid"
    assert isinstance(area, float) and area > 0, "plot area must be positive"
    assert soil_type in SOIL_TYPES, "unexpected soil type"
    assert isinstance(sample_date, str), "sample date must be a string"
    assert _is_recent_date(sample_date), "sample date is too old"
    return True

def _is_recent_date(date_str):
    """Check that the sample date falls within the last five years."""
    sample_date = datetime.datetime.fromisoformat(date_str).date()
    return (datetime.date.today() - sample_date).days <= 5 * 365

def run_random_tests(seed, count):
    """Run property checks on a series of randomly generated plots."""
    passed = 0
    for i in range(count):
        plot = generate_random_plot(seed + i)
        if validate_plot(plot, seed):
            passed += 1
    return passed, count
