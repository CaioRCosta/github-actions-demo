"""
Testes unitários para o módulo calculator.py
"""
import unittest
from calculator import (
    add, subtract, multiply, divide,
    power, factorial, is_prime,
    celsius_to_fahrenheit, fahrenheit_to_celsius
)


class TestAddition(unittest.TestCase):
    """Testes para a função add."""

    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-1, -4), -5)

    def test_add_zero(self):
        self.assertEqual(add(0, 0), 0)

    def test_add_floats(self):
        self.assertAlmostEqual(add(1.5, 2.5), 4.0)

    def test_add_positive_and_negative(self):
        self.assertEqual(add(10, -3), 7)


class TestSubtraction(unittest.TestCase):
    """Testes para a função subtract."""

    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_subtract_resulting_negative(self):
        self.assertEqual(subtract(3, 7), -4)

    def test_subtract_zero(self):
        self.assertEqual(subtract(5, 0), 5)

    def test_subtract_floats(self):
        self.assertAlmostEqual(subtract(5.5, 2.2), 3.3)


class TestMultiplication(unittest.TestCase):
    """Testes para a função multiply."""

    def test_multiply_positive_numbers(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(100, 0), 0)

    def test_multiply_negative_numbers(self):
        self.assertEqual(multiply(-2, -3), 6)

    def test_multiply_positive_and_negative(self):
        self.assertEqual(multiply(5, -2), -10)


class TestDivision(unittest.TestCase):
    """Testes para a função divide."""

    def test_divide_positive_numbers(self):
        self.assertEqual(divide(10, 2), 5.0)

    def test_divide_resulting_float(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_divide_negative(self):
        self.assertEqual(divide(-10, 2), -5.0)


class TestPower(unittest.TestCase):
    """Testes para a função power."""

    def test_power_positive(self):
        self.assertEqual(power(2, 10), 1024)

    def test_power_zero_exponent(self):
        self.assertEqual(power(99, 0), 1)

    def test_power_one_exponent(self):
        self.assertEqual(power(7, 1), 7)

    def test_power_fraction(self):
        self.assertAlmostEqual(power(4, 0.5), 2.0)


class TestFactorial(unittest.TestCase):
    """Testes para a função factorial."""

    def test_factorial_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_factorial_one(self):
        self.assertEqual(factorial(1), 1)

    def test_factorial_five(self):
        self.assertEqual(factorial(5), 120)

    def test_factorial_ten(self):
        self.assertEqual(factorial(10), 3628800)

    def test_factorial_negative_raises(self):
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_factorial_float_raises(self):
        with self.assertRaises(TypeError):
            factorial(3.5)


class TestIsPrime(unittest.TestCase):
    """Testes para a função is_prime."""

    def test_prime_two(self):
        self.assertTrue(is_prime(2))

    def test_prime_seventeen(self):
        self.assertTrue(is_prime(17))

    def test_not_prime_one(self):
        self.assertFalse(is_prime(1))

    def test_not_prime_zero(self):
        self.assertFalse(is_prime(0))

    def test_not_prime_composite(self):
        self.assertFalse(is_prime(15))

    def test_prime_large(self):
        self.assertTrue(is_prime(97))


class TestTemperatureConversion(unittest.TestCase):
    """Testes para conversão de temperatura."""

    def test_celsius_to_fahrenheit_freezing(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)

    def test_celsius_to_fahrenheit_boiling(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212.0)

    def test_celsius_to_fahrenheit_body(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(37), 98.6)

    def test_fahrenheit_to_celsius_freezing(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0.0)

    def test_fahrenheit_to_celsius_boiling(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(212), 100.0)

    def test_roundtrip_conversion(self):
        original = 25.0
        converted = fahrenheit_to_celsius(celsius_to_fahrenheit(original))
        self.assertAlmostEqual(converted, original)


if __name__ == "__main__":
    unittest.main()
