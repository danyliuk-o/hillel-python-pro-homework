import threading
import time
from urllib.request import Request, urlopen

URLS = [
    "https://www.python.org",
    "https://docs.python.org/3/",
    "https://pypi.org",
    "https://github.com",
    "https://www.wikipedia.org",
]


def download(url: str) -> None:
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urlopen(request, timeout=10) as response:
            content = response.read()
    except OSError as error:
        print(f"{url}: помилка завантаження ({error})")
    else:
        print(f"{url}: {len(content)} байт")


def download_sequentially(urls: list[str]) -> None:
    for url in urls:
        download(url)


def download_with_threads(urls: list[str]) -> None:
    threads = [threading.Thread(target=download, args=(url,)) for url in urls]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()


def measure_time(func, urls: list[str]) -> float:
    start = time.perf_counter()
    func(urls)
    return time.perf_counter() - start


def main() -> None:
    print("Послідовне завантаження:")
    sequential_time = measure_time(download_sequentially, URLS)
    print(f"Час: {sequential_time:.2f} с\n")

    print("Багатопотокове завантаження:")
    threaded_time = measure_time(download_with_threads, URLS)
    print(f"Час: {threaded_time:.2f} с\n")

    print(f"Потоки швидші у {sequential_time / threaded_time:.1f} раза")


if __name__ == "__main__":
    main()
