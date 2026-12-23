import asyncio
import random

QUEUE_SIZE = 5
TASKS_COUNT = 10
CONSUMERS_COUNT = 3


async def producer(queue: asyncio.Queue) -> None:
    for task_id in range(1, TASKS_COUNT + 1):
        await asyncio.sleep(1)
        await queue.put(task_id)
        print(f"Producer: додано завдання {task_id} (у черзі: {queue.qsize()})")

    for _ in range(CONSUMERS_COUNT):
        await queue.put(None)


async def consumer(queue: asyncio.Queue, name: str) -> None:
    while True:
        task_id = await queue.get()
        if task_id is None:
            queue.task_done()
            print(f"{name}: роботу завершено")
            break

        delay = random.uniform(2, 3)
        print(f"{name}: виконую завдання {task_id}")
        await asyncio.sleep(delay)
        print(f"{name}: завдання {task_id} виконано за {delay:.2f} с")
        queue.task_done()


async def main() -> None:
    queue = asyncio.Queue(maxsize=QUEUE_SIZE)
    await asyncio.gather(
        producer(queue),
        *(consumer(queue, f"Consumer {i}") for i in range(1, CONSUMERS_COUNT + 1)),
    )


if __name__ == "__main__":
    asyncio.run(main())
