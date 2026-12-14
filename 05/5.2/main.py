import random
import time
from multiprocessing import Pool, cpu_count

NUMBERS_COUNT = 10_000_000


def sum_even_positive(numbers: list[int]) -> int:
    return sum(number for number in numbers if number > 0 and number % 2 == 0)


def split_into_parts(numbers: list[int], parts_count: int) -> list[list[int]]:
    part_size = -(-len(numbers) // parts_count)
    return [numbers[i:i + part_size] for i in range(0, len(numbers), part_size)]


def sum_sequentially(parts: list[list[int]]) -> list[int]:
    return [sum_even_positive(part) for part in parts]


def sum_with_processes(parts: list[list[int]]) -> list[int]:
    with Pool(processes=len(parts)) as pool:
        return pool.map(sum_even_positive, parts)


def run_and_report(title: str, func, parts: list[list[int]]) -> float:
    start = time.perf_counter()
    results = func(parts)
    elapsed = time.perf_counter() - start

    print(f"{title}:")
    print(f"Суми частин: {results}")
    print(f"Загальна сума: {sum(results)}")
    print(f"Час: {elapsed:.2f} с\n")
    return elapsed


def main() -> None:
    numbers = [random.randint(-100, 1000) for _ in range(NUMBERS_COUNT)]
    parts = split_into_parts(numbers, max(1, cpu_count() - 2))

    print(f"Чисел: {len(numbers)}, частин: {len(parts)}\n")

    sequential_time = run_and_report("Послідовний варіант", sum_sequentially, parts)
    parallel_time = run_and_report("Багатопроцесорний варіант", sum_with_processes, parts)

    print(f"Відношення часу (послідовний / багатопроцесорний): {sequential_time / parallel_time:.2f}")


if __name__ == "__main__":
    main()
