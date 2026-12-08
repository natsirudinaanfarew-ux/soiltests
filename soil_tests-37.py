# === Stage 37: Миграции схемы ===
# Project: SoilTests
SCHEMA_VERSION = 3

MIGRATIONS = {
    1: _migrate_to_v1,
    2: _migrate_to_v2,
    3: _migrate_to_v3,
}


def migrate_schema(data, target_version):
    """Apply migration functions from the current schema version up to target_version."""
    current_version = data.get("__schema_version__", 0)
    if target_version < current_version:
        raise ValueError(
            f"Cannot migrate from schema v{current_version} down to v{target_version}"
        )
    if target_version == current_version:
        return data
    for version in range(current_version + 1, target_version + 1):
        if version not in MIGRATIONS:
            raise NotImplementedError(
                f"No migration defined for schema version {version}"
            )
        data = MIGRATIONS[version](data)
        data["__schema_version__"] = version
    return data


def _migrate_to_v1(data):
    """Introduce the '__schema_version__' marker and normalise sample names."""
    for site in data.get("sites", []):
        old = site.get("sample_name", "")
        site["sample_name"] = old.strip() if old else ""
    data["__schema_version__"] = 1
    return data


def _migrate_to_v2(data):
    """Add a 'soil_type' field to every site, defaulting to 'unknown'."""
    for site in data.get("sites", []):
        if "soil_type" not in site:
            site["soil_type"] = "unknown"
    data["__schema_version__"] = 2
    return data


def _migrate_to_v3(data):
    """Standardise the pH field name and add a default pH value for old samples."""
    for site in data.get("sites", []):
        if "ph" not in site and "pH" not in site:
            site["ph"] = 7.0
    data["__schema_version__"] = 3
    return data


def reset_schema(data):
    """Reset a data structure back to the initial schema version."""
    return migrate_schema(data, 0)


if __name__ == "__main__":
    sample = {
        "sites": [
            {
                "name": "  Plot A  ",
                "area": 12.5,
                "sample_name": "s1",
                "pH": 6.2,
                "fertilizers": [],
            }
        ]
    }
    print("Initial version:", sample.get("__schema_version__", 0))
    migrated = migrate_schema(sample, SCHEMA_VERSION)
    print("Migrated version:", migrated.get("__schema_version__", 0))
    print("Migrated sites:", migrated["sites"])
