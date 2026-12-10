# Лабораторная работа 4

Алгоритмический мини-пакет `algopack`: числа Фибоначчи, две сортировки, стек, генераторы тестовых данных и benchmark.

## Структура проекта

- `src/algopack/constants.py` — константы для генераторов и benchmark.
- `src/algopack/recurrence.py` — итеративная (`fibonacci_iter`) и рекурсивная (`fibonacci_rec`) функции Фибоначчи.
- `src/algopack/sorting.py` — сортировка вставками (`insertion_sort`) и слиянием (`merge_sort`).
- `src/algopack/structures.py` — стек (`Stack`) и исключение `EmptyStackError`.
- `src/algopack/generators.py` — генераторы списков (случайный, отсортированный, обратный, почти отсортированный, с дубликатами) с поддержкой `seed`.
- `src/algopack/benchmark.py` — замер времени работы сортировок и вывод в CSV.
- `tests/` — тесты на `pytest`.

## Установка и запуск

```bash
pip install -e .
pytest
python -m algopack.benchmark