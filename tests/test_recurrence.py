import pytest

from algopack.recurrence import fibonacci_iter, fibonacci_rec


def test_fibonacci_values():
    """Проверяет базовые значения чисел Фибоначчи."""
    assert fibonacci_iter(0) == 0
    assert fibonacci_iter(1) == 1
    assert fibonacci_iter(7) == 13
    assert fibonacci_rec(0) == 0
    assert fibonacci_rec(1) == 1
    assert fibonacci_rec(7) == 13


def test_fibonacci_invalid_input():
    """Проверяет ошибки на отрицательных числах и неверном типе."""
    with pytest.raises(ValueError):
        fibonacci_iter(-1)
    with pytest.raises(ValueError):
        fibonacci_rec(-5)
    with pytest.raises(TypeError):
        fibonacci_rec("5")
    with pytest.raises(TypeError):
        fibonacci_rec(True)