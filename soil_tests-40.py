# === Stage 40: Карточка записи ===
# Project: SoilTests
def render_soil_card(terrain, sample):
    """Render a compact soil-terrain card with its nested sample."""
    lines = []
    lines.append(f"Terrain: {terrain['name']}")
    lines.append(f"Area: {terrain['area']} ha")
    lines.append(f"Soil type: {terrain['soil_type']}")
    lines.append(f"Sample date: {terrain['sample_date']}")
    lines.append("-" * 24)
    lines.append("Sample:")
    lines.append(f"  ID: {sample['id']}")
    lines.append(f"  pH: {sample['ph']}")
    if sample.get('fertilizer'):
        lines.append(f"  Fertilizer: {sample['fertilizer']}")
    else:
        lines.append("  Fertilizer: none")
    return "\n".join(lines)


def build_soil_card(terrain, sample):
    """Build a soil-terrain card dictionary with nested sample."""
    card = dict(terrain)
    card['sample'] = sample
    return card


def summarize_soil_card(card):
    """Summarize a soil-terrain card as a one-line overview."""
    terrain = card
    sample = card.get('sample', {})
    ph = sample.get('ph', 'n/a')
    fertilizer = sample.get('fertilizer', 'none')
    return (f"{terrain['name']} ({terrain['area']} ha, "
            f"{terrain['soil_type']}, {terrain['sample_date']}) "
            f"-> pH {ph}, fertilizer {fertilizer}")
