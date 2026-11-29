# === Stage 23: Ключевые метрики ===
# Project: SoilTests
import statistics


def compute_project_metrics(samples):
    """Return key project metrics computed from a list of soil samples.

    Each sample is a dict with keys:
      area_name, area_area (float, hectares), soil_type, ph, sample_date
    The function returns a dict of aggregated metrics.
    """
    if not samples:
        return {
            "total_samples": 0,
            "total_area": 0.0,
            "avg_ph": None,
            "ph_std": None,
            "min_ph": None,
            "max_ph": None,
            "unique_soil_types": [],
            "avg_area": 0.0,
        }

    ph_values = [s["ph"] for s in samples if "ph" in s and s["ph"] is not None]
    area_values = [s["area_area"] for s in samples if "area_area" in s and s["area_area"] is not None]
    soil_types = sorted({s.get("soil_type", "unknown") for s in samples})

    total_area = sum(area_values)
    avg_ph = statistics.fmean(ph_values) if ph_values else None
    ph_std = statistics.pstdev(ph_values) if len(ph_values) > 1 else 0.0
    avg_area = statistics.fmean(area_values) if area_values else 0.0

    return {
        "total_samples": len(samples),
        "total_area": round(total_area, 4),
        "avg_ph": round(avg_ph, 3) if avg_ph is not None else None,
        "ph_std": round(ph_std, 3) if ph_std is not None else None,
        "min_ph": round(min(ph_values), 3) if ph_values else None,
        "max_ph": round(max(ph_values), 3) if ph_values else None,
        "unique_soil_types": soil_types,
        "avg_area": round(avg_area, 4),
    }


def format_metrics_report(metrics):
    """Return a nicely formatted text report for the given metrics dict."""
    width = 60
    lines = []
    bar = "=" * width
    lines.append(bar)
    lines.append("SOIL TESTS PROJECT REPORT".center(width))
    lines.append(bar)
    lines.append(f"Total samples        : {metrics['total_samples']}")
    lines.append(f"Total area (ha)      : {metrics['total_area']}")
    lines.append(f"Average area (ha)    : {metrics['avg_area']}")
    lines.append("")
    lines.append("PH ACIDITY ANALYSIS")
    lines.append("-" * width)
    if metrics["avg_ph"] is None:
        lines.append("PH: no data available")
    else:
        lines.append(f"Average PH           : {metrics['avg_ph']}")
        lines.append(f"Standard deviation   : {metrics['ph_std']}")
        lines.append(f"Minimum PH           : {metrics['min_ph']}")
        lines.append(f"Maximum PH           : {metrics['max_ph']}")
    lines.append("")
    lines.append(f"Soil types ({len(metrics['unique_soil_types'])}):")
    for soil_type in metrics["unique_soil_types"]:
        lines.append(f"  - {soil_type}")
    lines.append(bar)
    return "\n".join(lines)


def print_metrics_report(metrics):
    """Print the metrics report to standard output."""
    print(format_metrics_report(metrics))
