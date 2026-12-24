# === Stage 63: Замеры производительности ===
# Project: SoilTests
import time

def build_demo_records(count):
    """Build a list of demo SoilTest records for benchmarking."""
    records = []
    for i in range(count):
        records.append(
            {
                "id": i,
                "plot_name": f"plot_{i % 20}",
                "area": round((i * 3.5) % 500, 2),
                "soil_type": ["clay", "sandy", "loam"][i % 3],
                "ph": round(4.0 + (i % 10) / 2.0, 2),
                "nitrogen": round((i * 7) % 200, 1),
                "potassium": round((i * 11) % 300, 1),
                "phosphorus": round((i * 5) % 150, 1),
            }
        )
    return records


def time_section(func, data, label):
    """Time execution of a function and print elapsed seconds."""
    start = time.perf_counter()
    result = func(data)
    elapsed = time.perf_counter() - start
    print(f"[{label}] {elapsed:.6f} s for {len(data)} records")
    return result


def time_sorting(records):
    """Time sorting records by pH value."""
    return time_section(lambda d: sorted(d, key=lambda r: r["ph"]), records, "sort_by_ph")


def time_search(records, target_ph):
    """Time linear search for records within a pH range."""
    return time_section(
        lambda d: [r for r in d if r["ph"] <= target_ph], records, "filter_ph_range"
    )


def time_aggregation(records):
    """Time computing average nutrient levels."""
    return time_section(
        lambda d: {
            "avg_nitrogen": sum(r["nitrogen"] for r in d) / len(d),
            "avg_potassium": sum(r["potassium"] for r in d) / len(d),
            "avg_phosphorus": sum(r["phosphorus"] for r in d) / len(d),
        },
        records,
        "aggregate_nutrients",
    )


def time_grouping(records):
    """Time grouping records by soil type."""
    return time_section(
        lambda d: {
            soil: [r for r in d if r["soil_type"] == soil]
            for soil in {r["soil_type"] for r in d}
        },
        records,
        "group_by_soil_type",
    )


if __name__ == "__main__":
    COUNT = 1000
    data = build_demo_records(COUNT)
    print(f"Built {len(data)} demo records")
    print()
    time_sorting(data)
    time_search(data, 7.0)
    time_aggregation(data)
    time_grouping(data)
