# === Stage 30: Импорт из JSON ===
# Project: SoilTests
import json
from datetime import datetime


class SoilTestError(Exception):
    """Raised when a JSON record fails validation."""


def parse_soil_test(json_string):
    """Parse a JSON string into a list of accepted and rejected records.

    Each accepted record is a dict with keys:
        'id', 'site_name', 'area', 'soil_type', 'sample_date', 'ph', 'fertilizer'

    Each rejected record is a dict describing why it was rejected:
        'id', 'error'
    """
    accepted = []
    rejected = []

    try:
        data = json.loads(json_string)
    except (json.JSONDecodeError, TypeError) as exc:
        raise SoilTestError("Invalid JSON input: {}".format(exc))

    if not isinstance(data, list):
        raise SoilTestError("Top-level JSON must be a list")

    for index, record in enumerate(data):
        try:
            parsed = _validate_record(record, index)
            accepted.append(parsed)
        except SoilTestError as exc:
            rejected.append({'id': index, 'error': str(exc)})

    return accepted, rejected


def _validate_record(record, index):
    """Validate a single record against the required schema."""
    if not isinstance(record, dict):
        raise SoilTestError("Record {} is not an object".format(index))

    valid_keys = {
        'id', 'site_name', 'area', 'soil_type',
        'sample_date', 'ph', 'fertilizer'
    }
    unknown_keys = set(record.keys()) - valid_keys
    if unknown_keys:
        raise SoilTestError("Unexpected keys: {}".format(sorted(unknown_keys)))

    required = ['id', 'site_name', 'area', 'soil_type', 'sample_date', 'ph', 'fertilizer']
    for key in required:
        if key not in record or record[key] is None:
            raise SoilTestError("Missing field: {}".format(key))

    record['id'] = int(record['id'])
    record['area'] = float(record['area'])
    record['ph'] = float(record['ph'])

    _validate_soil_type(record)
    _validate_date(record)
    _validate_fertilizer(record)

    return record


def _validate_soil_type(record):
    """Check soil type against the allowed set."""
    allowed_types = {'clay', 'sandy', 'loam', 'peat', 'chalk'}
    if record['soil_type'] not in allowed_types:
        raise SoilTestError("Invalid soil_type: {}".format(record['soil_type']))


def _validate_date(record):
    """Validate sample date format as YYYY-MM-DD."""
    try:
        datetime.strptime(str(record['sample_date']), '%Y-%m-%d')
    except (ValueError, TypeError) as exc:
        raise SoilTestError("Invalid sample_date: {}".format(exc))


def _validate_fertilizer(record):
    """Validate fertilizer value is a non-negative number."""
    try:
        value = float(record['fertilizer'])
    except (ValueError, TypeError) as exc:
        raise SoilTestError("Invalid fertilizer value: {}".format(exc))

    if value < 0:
        raise SoilTestError("Fertilizer value must be non-negative")

    record['fertilizer'] = value
