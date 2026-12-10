import csv
from itertools import islice

CHUNK_SIZE = 20


def read_sales(file_path, chunk_size=CHUNK_SIZE):
    # читаємо CSV блоками по 20 рядків
    with open(file_path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        while chunk := list(islice(reader, chunk_size)):
            yield chunk
            # в пам'яті не більше 20 рядків
            chunk.clear()
