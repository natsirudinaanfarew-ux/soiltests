# === Stage 39: Табличный вывод ===
# Project: SoilTests
import textwrap


def truncate(value, limit):
    value = "" if value is None else str(value)
    if len(value) <= limit:
        return value
    return value[: limit - 3] + "..."


def build_row(sample, column_labels):
    cells = [truncate(sample.get(label), 20) for label in column_labels]
    return [f"{label}: {cell}" for label, cell in zip(column_labels, cells)]


def render_table(samples, column_labels, width):
    header = build_row({"name": column_labels[0]}, column_labels)
    lines = [f"{'SAMPLE ID':<{width}}"]
    for label in column_labels[1:]:
        cell = truncate(label, width)
        lines.append(f"{cell:<{width}}")
    lines.append(f"{'-' * width}")
    for sample in samples:
        row = build_row(sample, column_labels)
        lines.append(f"{row[0]:<{width}}")
        for cell in row[1:]:
            lines.append(f"{cell:<{width}}")
    return "\n".join(lines)


def print_soil_tests_report(samples, column_labels, width):
    print("SOIL TESTS REPORT")
    print("=" * width)
    print(render_table(samples, column_labels, width))
    print("=" * width)
