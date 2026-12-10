import random

from algopack.constants import DUPLICATES_MAX, SWAP_PART


def generate_random(n: int, seed: int):
    """Создает список из случайных чисел."""
    rng = random.Random(seed)
    result = []
    for i in range(n):
        result.append(rng.randint(-n, n))
    return result


def generate_sorted(n: int, seed: int):
    """Создает отсортированный список."""
    return list(range(n))


def generate_reversed(n: int, seed: int):
    """Создает список в обратном порядке."""
    return list(range(n, 0, -1))


def generate_nearly_sorted(n: int, seed: int):
    """Создает почти отсортированный список."""
    rng = random.Random(seed)
    arr = list(range(n))
    if n > 1:
        swaps = n // SWAP_PART
        if swaps < 1:
            swaps = 1
        for k in range(swaps):
            i = rng.randrange(n)
            j = rng.randrange(n)
            arr[i], arr[j] = arr[j], arr[i]
    return arr


def generate_many_duplicates(n: int, seed: int):
    """Создает список с большим количеством повторений."""
    rng = random.Random(seed)
    result = []
    for i in range(n):
        result.append(rng.randint(0, DUPLICATES_MAX))
    return result