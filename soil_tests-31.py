# === Stage 31: Экспорт в CSV ===
# Project: SoilTests
import csv
import io
from soiltests.sections import Section


def _quote_field(value):
    text = "" if value is None else str(value)
    if any(ch in text for ch in [',', '"', '\n', '\r']):
        return '"' + text.replace('"', '""') + '"'
    return text


def export_section_to_csv_string(section: Section) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    writer.writerow(["name", "area_ha", "soil_type", "sample_date"])
    writer.writerow([
        section.name,
        section.area_ha,
        section.soil_type,
        section.sample_date,
    ])
    return buffer.getvalue()


def export_sections_to_csv_string(sections) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    writer.writerow(["name", "area_ha", "soil_type", "sample_date"])
    for section in sections:
        writer.writerow([
            section.name,
            section.area_ha,
            section.soil_type,
            section.sample_date,
        ])
    return buffer.getvalue()


def build_sample_section() -> Section:
    return Section(
        name="North Field",
        area_ha=24.5,
        soil_type="chernozem",
        sample_date="2024-05-14",
    )


def main() -> None:
    sample = build_sample_section()
    csv_string = export_section_to_csv_string(sample)
    print(csv_string, end="")

    rows = [
        Section("East Field", 12.0, "podzol", "2024-05-15"),
        Section("West Field", 30.0, "chernozem", "2024-05-16"),
    ]
    multi_csv = export_sections_to_csv_string(rows)
    print(multi_csv, end="")


if __name__ == "__main__":
    main()
