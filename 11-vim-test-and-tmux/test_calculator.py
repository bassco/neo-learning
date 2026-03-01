"""Tests for the calculator module.

Use these tests to practice vim-test keybindings:
- Place cursor inside a test function and use <leader>t for TestNearest
- Use <leader>T to run all tests in this file
- Use <leader>a to run the entire test suite
- Use <leader>l to re-run the last test
- Use <leader>g to jump between test and source
"""
import pytest
from calculator import add, subtract, multiply, divide, power, factorial, fibonacci, is_prime


class TestBasicOperations:
    def test_add(self):
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0

    def test_add_floats(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_subtract(self):
        assert subtract(5, 3) == 2
        assert subtract(1, 1) == 0
        assert subtract(0, 5) == -5

    def test_multiply(self):
        assert multiply(3, 4) == 12
        assert multiply(-2, 3) == -6
        assert multiply(0, 100) == 0

    def test_divide(self):
        assert divide(10, 2) == 5
        assert divide(7, 2) == 3.5

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(1, 0)


class TestAdvancedOperations:
    def test_power(self):
        assert power(2, 3) == 8
        assert power(5, 0) == 1
        assert power(2, -1) == 0.5

    def test_factorial(self):
        assert factorial(0) == 1
        assert factorial(1) == 1
        assert factorial(5) == 120
        assert factorial(10) == 3628800

    def test_factorial_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_fibonacci(self):
        assert fibonacci(0) == []
        assert fibonacci(1) == [0]
        assert fibonacci(5) == [0, 1, 1, 2, 3]
        assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]

    def test_is_prime(self):
        assert is_prime(2) is True
        assert is_prime(17) is True
        assert is_prime(4) is False
        assert is_prime(1) is False
        assert is_prime(0) is False

    def test_primes_list(self):
        primes = [n for n in range(100) if is_prime(n)]
        assert primes[:10] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
