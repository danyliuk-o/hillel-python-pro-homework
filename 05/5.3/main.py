import random
import tempfile
import time
from multiprocessing import Pool
from pathlib import Path

FILES_COUNT = 6
LINES_PER_FILE = 400_000
WORDS_PER_LINE = 10
SEARCH_TEXT = "needle"
WORDS = [
    "python", "thread", "process", "file", "search", "data", "memory",
    "network", "server", "client", "queue", "lock", "event", "task",
    "result", "timer", "buffer", "stream", "cache", SEARCH_TEXT
]


def create_file(path: Path) -> None:
    with open(path, "w", encoding="utf-8") as file:
        for _ in range(LINES_PER_FILE):
            file.write(" ".join(random.choices(WORDS, k=WORDS_PER_LINE)) + "\n")


def create_files(directory: Path) -> list[Path]:
    paths = [directory / f"file_{number}.txt" for number in range(1, FILES_COUNT + 1)]
    for path in paths:
        create_file(path)
    return paths


def count_in_file(path: Path) -> int:
    count = 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            count += line.count(SEARCH_TEXT)
    return count


def search_sequentially(paths: list[Path]) -> list[int]:
    return [count_in_file(path) for path in paths]


def search_with_processes(paths: list[Path]) -> list[int]:
    with Pool(processes=len(paths)) as pool:
        return pool.map(count_in_file, paths)


def run_and_report(title: str, func, paths: list[Path]) -> float:
    start = time.perf_counter()
    results = func(paths)
    elapsed = time.perf_counter() - start

    print(f"{title}:")
    for path, count in zip(paths, results):
        print(f"{path.name}: {count}")
    print(f"Усього знайдено: {sum(results)}")
    print(f"Час: {elapsed:.2f} с\n")
    return elapsed


def main() -> None:
    with tempfile.TemporaryDirectory() as directory:
        paths = create_files(Path(directory))
        size_mb = sum(path.stat().st_size for path in paths) / 1024 / 1024

        print(f"Файлів: {len(paths)}, загальний розмір: {size_mb:.0f} МБ")
        print(f"Шукаємо: '{SEARCH_TEXT}'\n")

        sequential_time = run_and_report("Послідовний варіант", search_sequentially, paths)
        parallel_time = run_and_report("Багатопроцесорний варіант", search_with_processes, paths)

    print(f"Відношення часу (послідовний / багатопроцесорний): {sequential_time / parallel_time:.2f}")


if __name__ == "__main__":
    main()
