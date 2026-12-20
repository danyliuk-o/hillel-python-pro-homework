import asyncio
import random
import time

URLS = [
    "https://example.com/",
    "https://example.com/about",
    "https://example.com/blog",
    "https://example.com/contacts",
    "https://example.com/products",
    "https://example.com/faq",
    "https://example.com/news",
]


async def download_page(url: str) -> None:
    delay = random.uniform(1, 5)
    await asyncio.sleep(delay)
    print(f"Завантажено {url} за {delay:.2f} с")


async def main(urls: list) -> None:
    start = time.perf_counter()
    await asyncio.gather(*(download_page(url) for url in urls))
    print(f"\nУсього часу: {time.perf_counter() - start:.2f} с")


if __name__ == "__main__":
    asyncio.run(main(URLS))
