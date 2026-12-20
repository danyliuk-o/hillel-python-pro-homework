import math
import os
import sys
import time
from multiprocessing import Pool

NUMBER = 200_000
PROCESSES = os.cpu_count() or 4

sys.set_int_max_str_digits(0)


def product_of_range(bounds: tuple[int, int]) -> int:
    start, end = bounds
    result = 1
    for number in range(start, end + 1):
        result *= number
    return result


def split_range(number: int, parts: int) -> list[tuple[int, int]]:
    step = number // parts
    ranges = []
    start = 1
    for index in range(parts):
        end = number if index == parts - 1 else start + step - 1
        ranges.append((start, end))
        start = end + 1
    return ranges


def factorial_sequential(number: int) -> int:
    return product_of_range((1, number))


def factorial_with_processes(number: int) -> int:
    ranges = split_range(number, PROCESSES)
    with Pool(processes=PROCESSES) as pool:
        parts = pool.map(product_of_range, ranges)
    return math.prod(parts)


def run_and_report(title: str, func, number: int) -> tuple[int, float]:
    start = time.perf_counter()
    result = func(number)
    elapsed = time.perf_counter() - start

    digits = str(result)
    print(f"{title}:")
    print(f"Факторіал {number}! має {len(digits)} цифр")
    print(f"Початок: {digits[:20]}...")
    print(f"Час: {elapsed:.2f} с\n")
    return result, elapsed


def main() -> None:
    print(f"Обчислюємо {NUMBER}!, процесів: {PROCESSES}\n")

    sequential_result, sequential_time = run_and_report("Послідовний варіант", factorial_sequential, NUMBER)
    parallel_result, parallel_time = run_and_report("Багатопроцесорний варіант", factorial_with_processes, NUMBER)

    print(f"Результати збігаються: {sequential_result == parallel_result}")
    print(f"Відношення часу (послідовний / багатопроцесорний): {sequential_time / parallel_time:.2f}")


if __name__ == "__main__":
    main()
