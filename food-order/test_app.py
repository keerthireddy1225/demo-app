import unittest
from app import total

class TestTotal(unittest.TestCase):
    def test_valid_order(self):
        self.assertEqual(total("pizza", 2), 400)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            total("pizza", -5)
