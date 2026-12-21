# === Stage 57: Тесты основных операций ===
# Project: SoilTests
import unittest


class TestPlot(unittest.TestCase):
    def test_create_plot(self):
        plot = Plot(name="North Field", area=5000, soil_type="loam", sampling_date="2024-05-01")
        self.assertEqual(plot.name, "North Field")
        self.assertEqual(plot.area, 5000)
        self.assertEqual(plot.soil_type, "loam")
        self.assertEqual(plot.sampling_date, "2024-05-01")

    def test_default_soil_type(self):
        plot = Plot(name="North Field", area=5000)
        self.assertEqual(plot.soil_type, "unknown")
        self.assertEqual(plot.sampling_date, "")

    def test_edit_name(self):
        plot = Plot(name="North Field", area=5000, soil_type="loam", sampling_date="2024-05-01")
        plot.name = "South Field"
        self.assertEqual(plot.name, "South Field")

    def test_edit_area(self):
        plot = Plot(name="North Field", area=5000, soil_type="loam", sampling_date="2024-05-01")
        plot.area = 7500
        self.assertEqual(plot.area, 7500)

    def test_edit_soil_type(self):
        plot = Plot(name="North Field", area=5000, soil_type="loam", sampling_date="2024-05-01")
        plot.soil_type = "clay"
        self.assertEqual(plot.soil_type, "clay")

    def test_edit_sampling_date(self):
        plot = Plot(name="North Field", area=5000, soil_type="loam", sampling_date="2024-05-01")
        plot.sampling_date = "2024-06-01"
        self.assertEqual(plot.sampling_date, "2024-06-01")

    def test_area_must_be_positive(self):
        with self.assertRaises(ValueError):
            Plot(name="North Field", area=0, soil_type="loam", sampling_date="2024-05-01")
        with self.assertRaises(ValueError):
            Plot(name="North Field", area=-100, soil_type="loam", sampling_date="2024-05-01")

    def test_name_must_be_non_empty(self):
        with self.assertRaises(ValueError):
            Plot(name="", area=5000, soil_type="loam", sampling_date="2024-05-01")

    def test_soil_type_must_be_non_empty(self):
        with self.assertRaises(ValueError):
            Plot(name="North Field", area=5000, soil_type="", sampling_date="2024-05-01")

    def test_sampling_date_must_be_valid(self):
        with self.assertRaises(ValueError):
            Plot(name="North Field", area=5000, soil_type="loam", sampling_date="not-a-date")

    def test_repr(self):
        plot = Plot(name="North Field", area=5000, soil_type="loam", sampling_date="2024-05-01")
        self.assertEqual(repr(plot), "Plot(name='North Field', area=5000, soil_type='loam', sampling_date='2024-05-01')")


if __name__ == "__main__":
    unittest.main()
