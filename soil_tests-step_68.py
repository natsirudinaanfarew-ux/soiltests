# === Stage 68: Вспомогательные функции ===
# Project: SoilTests
"""Stage 68 helpers for SoilTests."""


def normalize_name(raw_name):
    """Return a cleaned soil site name."""
    if raw_name is None:
        return ""
    return " ".join(raw_name.strip().split())


def build_site_label(site):
    """Build a human-readable site label from a site dict."""
    return "{} ({:.0f} ha)".format(site["name"], site["area"])


def format_sample_id(sample_index):
    """Build a sample identifier from its zero-based index."""
    return "S{:03d}".format(sample_index + 1)


def classify_soil_texture(organic_matter, clay_content):
    """Classify soil texture from organic matter and clay content."""
    if organic_matter >= 3.0:
        return "peaty"
    if clay_content >= 40.0:
        return "clay"
    if clay_content <= 12.0:
        return "sandy"
    return "loam"


def compute_sample_weight(site, sample_index):
    """Compute the sampling weight of a sample within a site."""
    return (site["area"] / 10.0) * (sample_index + 1)


def summarize_site(site):
    """Summarize a soil site into a single-line description."""
    return "{} — {} ha, {} soil, sampled {}".format(
        build_site_label(site),
        site["area"],
        site["soil_type"],
        site["sample_date"],
    )


def parse_date(text):
    """Parse a date string into a normalized ISO date string."""
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            continue
    raise ValueError("Unrecognized date format: {}".format(text))


def count_sites_by_type(sites):
    """Count soil sites grouped by soil type."""
    counts = {}
    for site in sites:
        counts[site["soil_type"]] = counts.get(site["soil_type"], 0) + 1
    return counts


def total_area(sites):
    """Return the total area covered by the given sites."""
    return sum(site["area"] for site in sites)


def average_organic_matter(samples):
    """Return the average organic matter content across samples."""
    if not samples:
        return 0.0
    return sum(sample["organic_matter"] for sample in samples) / len(samples)


def find_sample_by_id(samples, sample_id):
    """Return the first sample matching the given identifier."""
    for sample in samples:
        if sample["id"] == sample_id:
            return sample
    return None


from datetime import datetime
