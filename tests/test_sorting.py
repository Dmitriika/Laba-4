import pytest

from algopack.sorting import insertion_sort, merge_sort


def test_insertion_sort():
    """Проверяет insertion_sort на всех основных случаях."""
    assert insertion_sort([]) == []
    assert insertion_sort([5]) == [5]
    assert insertion_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert insertion_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert insertion_sort([2, 1, 2, 3, 1]) == [1, 1, 2, 2, 3]
    assert insertion_sort([-3, 0, -1, 5, -10]) == [-10, -3, -1, 0, 5]


def test_merge_sort():
    """Проверяет merge_sort на всех основных случаях."""
    assert merge_sort([]) == []
    assert merge_sort([5]) == [5]
    assert merge_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert merge_sort([2, 1, 2, 3, 1]) == [1, 1, 2, 2, 3]
    assert merge_sort([-3, 0, -1, 5, -10]) == [-10, -3, -1, 0, 5]


def test_sorting_does_not_change_input():
    """Проверяет, что исходный список не меняется."""
    data = [3, 1, 2]
    insertion_sort(data)
    merge_sort(data)
    assert data == [3, 1, 2]


def test_sorting_wrong_type():
    """Проверяет TypeError при неверном типе."""
    with pytest.raises(TypeError):
        insertion_sort("abc")
    with pytest.raises(TypeError):
        merge_sort([1, "a"])