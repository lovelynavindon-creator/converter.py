"""
Unit tests for Smart Unit Converter using unittest.
Run with: python -m unittest test_unit_converter.py -v
"""

import unittest
from unit_converter import convert_length, convert_weight, convert_temperature


class TestSmartUnitConverter(unittest.TestCase):
    """Test cases for length, weight, and temperature conversions."""

    def test_length_km_to_m_and_inch(self):
        """Test converting km to m and m to inch."""
        self.assertAlmostEqual(convert_length(2.5, "km", "m"), 2500.0, places=4)
        self.assertAlmostEqual(convert_length(1.0, "m", "inch"), 39.3701, places=4)
        self.assertAlmostEqual(convert_length(100, "cm", "m"), 1.0, places=4)

    def test_weight_kg_to_g_and_lb(self):
        """Test converting kg to g and lb to kg."""
        self.assertAlmostEqual(convert_weight(1.5, "kg", "g"), 1500.0, places=4)
        self.assertAlmostEqual(convert_weight(1.0, "kg", "lb"), 2.2046, places=4)
        self.assertAlmostEqual(convert_weight(500, "g", "kg"), 0.5, places=4)

    def test_temperature_conversions(self):
        """Test valid Celsius, Fahrenheit, and Kelvin conversions."""
        self.assertAlmostEqual(convert_temperature(0, "C", "F"), 32.0, places=2)
        self.assertAlmostEqual(convert_temperature(100, "C", "K"), 373.15, places=2)
        self.assertAlmostEqual(convert_temperature(32, "F", "C"), 0.0, places=2)
        self.assertAlmostEqual(convert_temperature(0, "K", "C"), -273.15, places=2)

    def test_unknown_unit_raises_value_error(self):
        """Test that unknown units raise ValueError across all categories."""
        with self.assertRaises(ValueError):
            convert_length(10, "miles", "km")
        with self.assertRaises(ValueError):
            convert_weight(5, "kg", "tons")
        with self.assertRaises(ValueError):
            convert_temperature(25, "C", "R")

    def test_temperature_below_absolute_zero(self):
        """Test that temperatures below absolute zero raise ValueError."""
        with self.assertRaises(ValueError):
            convert_temperature(-274, "C", "K")
        with self.assertRaises(ValueError):
            convert_temperature(-460, "F", "C")
        with self.assertRaises(ValueError):
            convert_temperature(-1, "K", "C")

    def test_negative_length_and_weight(self):
        """Test that negative length and weight values raise ValueError."""
        with self.assertRaises(ValueError):
            convert_length(-5, "m", "cm")
        with self.assertRaises(ValueError):
            convert_weight(-2, "kg", "g")


if __name__ == "__main__":
    unittest.main()
