import time

from algopack.constants import BENCHMARK_REPEATS, BENCHMARK_SEED, BENCHMARK_SIZES
from algopack.generators import (
    generate_many_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algopack.sorting import insertion_sort, merge_sort


def run_benchmark():
    """Замеряет время сортировок и печатает результат в CSV."""
    datasets = [
        ("random", generate_random),
        ("sorted", generate_sorted),
        ("reversed", generate_reversed),
        ("nearly_sorted", generate_nearly_sorted),
        ("many_duplicates", generate_many_duplicates),
    ]
    algorithms = [
        ("insertion_sort", insertion_sort),
        ("merge_sort", merge_sort),
    ]

    print("dataset,size,algorithm,avg_time_ms")

    for dataset_name, gen_func in datasets:
        for size in BENCHMARK_SIZES:
            base_data = gen_func(size, BENCHMARK_SEED)
            for algo_name, sort_func in algorithms:
                total_time = 0.0
                for k in range(BENCHMARK_REPEATS):
                    data_copy = base_data.copy()
                    start = time.perf_counter()
                    sort_func(data_copy)
                    total_time += time.perf_counter() - start
                avg_ms = (total_time / BENCHMARK_REPEATS) * 1000
                print(f"{dataset_name},{size},{algo_name},{avg_ms:.3f}")

if __name__ == "__main__":
    run_benchmark()