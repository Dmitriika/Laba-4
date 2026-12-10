def fibonacci_iter(n: int):
    """Считает n-е число Фибоначчи итеративно."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n должно быть больше или равно 0")

    a = 0
    b = 1
    for i in range(n):
        a, b = b, a + b
    return a


def fibonacci_rec(n: int):
    """Считает n-е число Фибоначчи рекурсивно."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n должно быть больше или равно 0")

    if n <= 1:
        return n
    return fibonacci_rec(n - 1) + fibonacci_rec(n - 2)