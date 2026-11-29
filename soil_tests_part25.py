# === Stage 25: Активность по дням недели ===
# Project: SoilTests
"""SoilTests.activity_map: textual weekly activity map for soil sampling."""

from collections import Counter

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


def build_activity_map(sample_days):
    """Build a Counter mapping each weekday to the number of samples taken.

    Parameters
    ----------
    sample_days : iterable of str
        Weekday names on which samples were collected.

    Returns
    -------
    collections.Counter
        Mapping of weekday name to sample count.
    """
    return Counter(sample_days)


def format_activity_map(activity_map, weekdays=None):
    """Return a readable textual representation of the activity map.

    Parameters
    ----------
    activity_map : Mapping
        Mapping of weekday name to sample count.
    weekdays : sequence of str, optional
        Ordered list of weekday names to display. Defaults to WEEKDAYS.

    Returns
    -------
    str
        Lines in the form "Monday: 3".
    """
    if weekdays is None:
        weekdays = WEEKDAYS
    lines = []
    for weekday in weekdays:
        lines.append(f"{weekday}: {activity_map.get(weekday, 0)}")
    return "\n".join(lines)


def busiest_day(activity_map):
    """Return the weekday with the highest sample count.

    Parameters
    ----------
    activity_map : Mapping
        Mapping of weekday name to sample count.

    Returns
    -------
    str
        The busiest weekday. Returns an empty string when nothing sampled.
    """
    busiest = max(activity_map.items(), key=lambda item: item[1], default=None)
    return busiest[0] if busiest else ""


def summarize_activity(sample_days):
    """Build and return a summary report of sampling activity.

    Parameters
    ----------
    sample_days : iterable of str
        Weekday names on which samples were collected.

    Returns
    -------
    str
        Multi-line report including totals, the activity map, and the busiest day.
    """
    activity_map = build_activity_map(sample_days)
    total = sum(activity_map.values())
    report = []
    report.append(f"Total samples: {total}")
    report.append("Activity by weekday:")
    report.append(format_activity_map(activity_map))
    busiest = busiest_day(activity_map)
    report.append(f"Busiest day: {busiest}" if busiest else "Busiest day: none")
    return "\n".join(report)
