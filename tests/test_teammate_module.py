import unittest
from teammate_module import calculate_discount

class TestTeammateModule(unittest.TestCase):
    def test_valid_discount(self):
        self.assertEqual(calculate_discount(100, 20), 80.0)

    def test_invalid_negative(self):
        with self.assertRaises(ValueError):
            calculate_discount(-10, 10)
