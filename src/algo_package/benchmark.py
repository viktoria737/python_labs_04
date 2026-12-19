import csv
import time

from . import generators, sorting


def run_benchmark():
    sizes = [100, 1000, 10000]
    repeats = 5
    algorithms = {
        "Insertion Sort": sorting.insertion_sort,
        "Merge Sort": sorting.merge_sort
    }
    gen_funcs = {
        "Random": generators.generate_random,
        "Sorted": generators.generate_sorted,
        "Reversed": generators.generate_reversed,
        "Almost Sorted": generators.generate_almost_sorted,
        "Duplicates": generators.generate_duplicates
    }

    results = []
    header = ["Algorithm", "Dataset", "Size", "Avg Time (s)", "Expected Complexity"]

    expected_complexity = {
        "Insertion Sort": "O(n^2)",
        "Merge Sort": "O(n log n)"
    }

    for alg_name, alg_func in algorithms.items():
        for gen_name, gen_func in gen_funcs.items():
            for size in sizes:
                times = []
                for _ in range(repeats):
                    data = gen_func(size, seed=42)
                    start = time.perf_counter()
                    alg_func(data.copy())
                    end = time.perf_counter()
                    times.append(end - start)
                avg_time = sum(times) / len(times)
                results.append([
                    alg_name, gen_name, size, f"{avg_time:.6f}", expected_complexity[alg_name]
                ])

    with open("benchmark_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(results)

    print("| " + " | ".join(header) + " |")
    print("|" + "|".join(["---"] * len(header)) + "|")
    for row in results:
        print("| " + " | ".join(map(str, row)) + " |")
