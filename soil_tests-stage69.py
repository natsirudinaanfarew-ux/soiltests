# === Stage 69: Демонстрационный сценарий ===
# Project: SoilTests
def demo():
    from soiltests import SoilPlot, SoilSample

    plot = SoilPlot("North Field", 12.5, "loam", "2024-05-01")
    print(f"Plot: {plot.name}, area: {plot.area} ha, soil: {plot.soil_type}")

    sample = SoilSample(plot, "P-001", 6.2)
    print(f"Sample {sample.id}: pH {sample.ph}")

    if sample.ph < 5.5:
        print(f"Sample {sample.id} is too acidic; apply lime.")
    elif sample.ph > 7.5:
        print(f"Sample {sample.id} is too alkaline; apply sulfur.")
    else:
        print(f"Sample {sample.id} pH is within the recommended range.")

    print(f"Report generated for plot {plot.name}.")
