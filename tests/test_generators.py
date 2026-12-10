from algopack.generators import (
    generate_many_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)


def test_generators_seed():
    """Проверяет воспроизводимость с одинаковым seed."""
    assert generate_random(20, seed=5) == generate_random(20, seed=5)
    assert generate_nearly_sorted(20, seed=5) == generate_nearly_sorted(20, seed=5)
    assert generate_many_duplicates(20, seed=5) == generate_many_duplicates(20, seed=5)


def test_generators_basic():
    """Проверяет отсортированный и обратный генераторы."""
    assert generate_sorted(4, seed=1) == [0, 1, 2, 3]
    assert generate_reversed(4, seed=1) == [4, 3, 2, 1]