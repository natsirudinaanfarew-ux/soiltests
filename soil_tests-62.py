# === Stage 62: Проверка целостности ===
# Project: SoilTests
from datetime import date


def normalize_sample(sample):
    if sample is None:
        return None
    corrected = dict(sample)
    for field in ("name", "soil_type"):
        if field in corrected and corrected[field] is None:
            corrected[field] = "unknown"
    if "area" in corrected and corrected["area"] is None:
        corrected["area"] = 0.0
    if "pH" in corrected and corrected["pH"] is None:
        corrected["pH"] = 7.0
    return corrected


def validate_sample(sample):
    if not isinstance(sample, dict):
        return False
    required = ("name", "soil_type", "area", "pH", "date")
    for field in required:
        if field not in sample:
            return False
    if not isinstance(sample["area"], (int, float)) or sample["area"] < 0:
        return False
    if not isinstance(sample["pH"], (int, float)) or not (0 <= sample["pH"] <= 14):
        return False
    if sample["date"] is None or not isinstance(sample["date"], date):
        return False
    return True


def repair_samples(samples):
    repaired = []
    for sample in samples:
        if sample is None:
            continue
        if not validate_sample(sample):
            continue
        repaired.append(normalize_sample(sample))
    return repaired


def detect_duplicates(samples):
    seen = {}
    duplicates = []
    for sample in samples:
        key = sample.get("name", "unknown")
        if key in seen:
            duplicates.append((seen[key], sample))
        else:
            seen[key] = sample
    return duplicates


def check_integrity(samples):
    report = {
        "total": len(samples),
        "valid": 0,
        "invalid": 0,
        "duplicates": [],
        "repaired": [],
    }
    repaired = repair_samples(samples)
    report["repaired"] = repaired
    for sample in repaired:
        if validate_sample(sample):
            report["valid"] += 1
        else:
            report["invalid"] += 1
    report["duplicates"] = detect_duplicates(repaired)
    return report
