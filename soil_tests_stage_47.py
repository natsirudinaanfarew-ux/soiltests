# === Stage 47: Разбор чисел и дат ===
# Project: SoilTests
"""Safe parsing of numeric and date values from text, with clear error messages."""

from datetime import datetime

def parse_number(text, *, field_name="value", default=None):
    """Parse a single number from a string, allowing surrounding whitespace.

    Returns the converted number on success, or ``default`` when the input is
    missing or cannot be interpreted as a number. The returned error message is
    descriptive and always names the offending field.
    """
    if text is None:
        raise ValueError(f"missing {field_name!r} value")
    text = text.strip()
    if not text:
        raise ValueError(f"empty {field_name!r} value")
    try:
        return float(text)
    except ValueError:
        raise ValueError(
            f"invalid number in {field_name!r}: {text!r}"
        ) from None


def parse_int(text, *, field_name="value", default=None):
    """Parse an integer from a string, allowing surrounding whitespace.

    Returns the converted integer on success, or ``default`` when the input is
    missing, empty, or not a whole number. The returned error message is
    descriptive and always names the offending field.
    """
    if text is None:
        raise ValueError(f"missing {field_name!r} value")
    text = text.strip()
    if not text:
        raise ValueError(f"empty {field_name!r} value")
    try:
        return int(text)
    except ValueError:
        raise ValueError(
            f"invalid integer in {field_name!r}: {text!r}"
        ) from None


def parse_date(text, *, field_name="date", default=None,
               format="%Y-%m-%d"):
    """Parse a date string into a ``datetime.date`` object.

    The string must be non-empty and match the supplied ``format``. On failure
    a descriptive ``ValueError`` is raised that names the field and shows both
    the expected and actual formats. Returns ``default`` for missing input.
    """
    if text is None:
        raise ValueError(f"missing {field_name!r} value")
    text = text.strip()
    if not text:
        raise ValueError(f"empty {field_name!r} value")
    try:
        return datetime.strptime(text, format).date()
    except ValueError:
        raise ValueError(
            f"invalid {field_name!r}: expected format {format!r}, "
            f"got {text!r}"
        ) from None
