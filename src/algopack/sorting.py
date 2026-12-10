def insertion_sort(items: list):
    """Сортировка вставками. Возвращает новый список, исходный не меняет.

    Если передать не список или несравнимые элементы, будет TypeError.
    """
    if not isinstance(items, list):
        raise TypeError("Нужен список")

    arr = items.copy()
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > current:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr


def merge(left: list, right: list):
    """Объединяет два отсортированных списка в один."""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(items: list):
    """Сортировка слиянием. Возвращает новый список, исходный не меняет.

    Если передать не список или несравнимые элементы, будет TypeError.
    """
    if not isinstance(items, list):
        raise TypeError("Нужен список")

    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return merge(left, right)