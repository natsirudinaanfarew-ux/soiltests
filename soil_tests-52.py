# === Stage 52: Шаблоны записей ===
# Project: SoilTests
from dataclasses import dataclass, field
from typing import List


@dataclass
class SoilSection:
    name: str
    area: float
    soil_type: str
    sample_date: str


@dataclass
class SoilSample:
    section_name: str
    ph: float
    nitrogen: float
    phosphorus: float
    potassium: float


def make_soil_section(name, area, soil_type, sample_date) -> SoilSection:
    return SoilSection(
        name=name,
        area=area,
        soil_type=soil_type,
        sample_date=sample_date,
    )


def build_sample_template() -> dict:
    template = {
        "section_name": "",
        "ph": 0.0,
        "nitrogen": 0.0,
        "phosphorus": 0.0,
        "potassium": 0.0,
    }
    return template


def apply_template_overrides(template, overrides) -> dict:
    updated = dict(template)
    for key, value in overrides.items():
        if key in updated:
            updated[key] = value
        else:
            updated[key] = value
    return updated


def create_sample_with_overrides(overrides) -> SoilSample:
    template = build_sample_template()
    filled = apply_template_overrides(template, overrides)
    return SoilSample(
        section_name=filled["section_name"],
        ph=filled["ph"],
        nitrogen=filled["nitrogen"],
        phosphorus=filled["phosphorus"],
        potassium=filled["potassium"],
    )


def register_sections(sections: List[SoilSection]) -> List[SoilSection]:
    return sections


def find_section_by_name(sections, target_name) -> SoilSection:
    for section in sections:
        if section.name == target_name:
            return section
    raise KeyError(f"Section '{target_name}' not found")


def report_sections(sections: List[SoilSection]) -> str:
    lines = []
    for section in sections:
        lines.append(
            f"Section: {section.name} | Area: {section.area} | Type: {section.soil_type} | Date: {section.sample_date}"
        )
    return "\n".join(lines)
