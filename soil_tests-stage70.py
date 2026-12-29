# === Stage 70: Самопроверка ===
# Project: SoilTests
def run_self_check():
    errors = []
    try:
        import soil_tests as app

        # Entity: plot
        plot = app.make_plot("North Field", 5000, "loam", "2024-05-12")
        assert plot.name == "North Field"
        assert plot.area == 5000
        assert plot.soil_type == "loam"
        assert plot.sample_date == "2024-05-12"

        # Entity: sample
        sample = app.make_sample(plot, "soil", 6.5)
        assert sample.plot_name == "North Field"
        assert sample.type == "soil"
        assert sample.ph == 6.5

        # Fertilizer recommendation
        rec = app.recommend(sample)
        assert rec is not None
        assert isinstance(rec, dict)
        assert "fertilizer" in rec
        assert "reason" in rec

        # Field analysis report
        report = app.analyze_field([plot, sample])
        assert report["field_name"] == "North Field"
        assert report["ph"] == 6.5

        # pH classification
        assert app.classify_ph(4.0) == "acidic"
        assert app.classify_ph(6.5) == "neutral"
        assert app.classify_ph(8.5) == "alkaline"

        # pH adjustment simulation
        adjusted = app.adjust_ph(sample, 7.0)
        assert adjusted["ph"] == 7.0

        # Fertilizer application
        applied = app.apply_fertilizer(sample, rec["fertilizer"], 20)
        assert applied["amount"] == 20

        # Collection
        collection = app.make_collection("North Field", "2024-05-12")
        collection.add_sample(sample)
        assert len(collection.samples) == 1

        # Collection report
        coll_report = app.report_collection(collection)
        assert coll_report["field_name"] == "North Field"
        assert len(coll_report["samples"]) == 1

        print("Self-check passed: all modules functional.")
        return errors
    except Exception as exc:  # noqa: BLE001
        errors.append(str(exc))
        print("Self-check failed:", exc)
    return errors


if __name__ == "__main__":
    report = run_self_check()
    if not report:
        print("SoilTests is ready.")
    else:
        print("SoilTests needs fixes:")
        for issue in report:
            print(" -", issue)
