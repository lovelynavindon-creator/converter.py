"""How to write tests with unittest, shown on a small DIFFERENT function (minutes to hours and minutes).

Run:  python -m unittest -v unittest_example
Then write test_converter.py the same way for your own conversion functions, using the rows in test_cases.csv.
"""
import unittest


def minutes_to_hours(minutes):
    """Return (hours, minutes) for a whole number of minutes. Refuse negative numbers."""
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    return divmod(minutes, 60)


def km_per_hour(km, hours):
    """Average speed. Refuse a zero or negative time."""
    if hours <= 0:
        raise ValueError("hours must be more than 0")
    return km / hours


class ExampleTests(unittest.TestCase):
    def test_whole_hours(self):
        self.assertEqual(minutes_to_hours(120), (2, 0))

    def test_hours_and_minutes(self):
        self.assertEqual(minutes_to_hours(135), (2, 15))

    def test_negative_is_refused(self):
        with self.assertRaises(ValueError):
            minutes_to_hours(-5)

    def test_decimal_results_use_assertAlmostEqual(self):
        # floats are not exact: compare to a number of decimal places instead of with ==
        self.assertAlmostEqual(km_per_hour(10, 3), 3.3333, places=4)

    def test_zero_time_is_refused(self):
        with self.assertRaises(ValueError):
            km_per_hour(10, 0)


if __name__ == "__main__":
    unittest.main()
