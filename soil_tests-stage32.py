# === Stage 32: Импорт из CSV ===
# Project: SoilTests
"""
soiltests_csv.py

Import soil tests from a CSV string.
The CSV has a header row. Column names are matched to the fields of a
SoilTest record (name, area, soil_type, sample_date). Empty lines are skipped.
"""

import csv
from io import StringIO


def _blank(line):
    return line is None or line.strip() == ""


def parse_csv_string(text):
    """Parse a CSV string into a list of SoilTest records.

    The first non-empty line is treated as the header. It is matched to the
    fields of SoilTest by name (case-insensitive). Empty lines are skipped.
    Returns an empty list when the input has no header line.
    """
    reader = csv.reader(StringIO(text))
    rows = [row for row in reader]

    headers = _coerce_headers(rows, 0)
    if not headers:
        return []

    index = {name.strip(): i for i, name in enumerate(headers)}

    records = []
    for row in rows[1:]:
        if _blank(row):
            continue
        records.append(_build_record(index, row))
    return records


def _coerce_headers(rows, first_row):
    headers = rows[first_row] if first_row < len(rows) else []
    headers = [h for h in headers if h.strip() != ""]
    return headers if headers else None


def _build_record(index, row):
    try:
        area = float(row[index["area"]].strip())
    except (KeyError, ValueError, IndexError):
        area = 0.0

    try:
        sample_date = row[index["sample_date"]].strip()
    except (KeyError, IndexError):
        sample_date = ""

    return SoilTest(
        name=row[index["name"]].strip(),
        area=area,
        soil_type=row[index["soil_type"]].strip(),
        sample_date=sample_date,
    )


class SoilTest:
    """A single soil test result for one plot."""

    def __init__(self, name, area, soil_type, sample_date):
        self.name = name
        self.area = area
        self.soil_type = soil_type
        self.sample_date = sample_date

    def __repr__(self):
        return (
            f"SoilTest(name={self.name!r}, area={self.area}, "
            f"soil_type={self.soil_type!r}, sample_date={self.sample_date!r})"
        )
