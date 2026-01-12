import unittest
from src.calculator import add, divide


class TestCalculator(unittest.TestCase):
    def test_add_two_numbers(self):
        result = add(2,3)
        self.assertEqual(result, 5)

    def test_add_negative_numbers(self):
        result = add(-2,-3)
        self.assertEqual(result,-5)    

    def test_divide(self):
        result = divide(10,2)
        self.assertEqual(result,5)

    def test_divide_by_zero_should_return_error(self):
        with self.assertRaises(ValueError):
            divide(10,0)   



