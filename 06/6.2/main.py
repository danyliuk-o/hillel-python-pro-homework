import asyncio

import aiohttp

URLS = [
    "https://httpbin.org/delay/3",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/4",
    "https://httpbin.org/wrong/",
    "https://httpbin.org/delay/1",
    "https://hard.rozetka.com.ua/ua/videocards/c80087/",
]


async def fetch_content(url: str) -> int | str:
    try:
        async with aiohttp.ClientSession() as session, session.get(url) as resp:
            await resp.text()
            return resp.status
    except aiohttp.ClientError as error:
        return f"Помилка запиту: {error}"
    except TimeoutError:
        return "Помилка запиту: час очікування вичерпано"


async def fetch_all(urls: list) -> None:
    statuses = await asyncio.gather(*(fetch_content(url) for url in urls))
    for url, status in zip(urls, statuses):
        print(f"URL: {url}, Status: {status}")


if __name__ == "__main__":
    asyncio.run(fetch_all(URLS))
