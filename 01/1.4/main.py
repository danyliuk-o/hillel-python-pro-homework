from decimal import Decimal

# Denominations in euro cents
BANKNOTES = (50000, 20000, 10000, 5000, 2000, 1000, 500)
COINS = (200, 100, 50, 20, 10, 5, 2, 1)


def to_cents(amount: str) -> int:
    return int(Decimal(amount.strip().replace(",", ".")) * 100)


def split_amount(cents: int) -> dict[int, int]:
    result = {}
    for nominal in BANKNOTES + COINS:
        count, cents = divmod(cents, nominal)
        if count:
            result[nominal] = count
    return result


def format_nominal(nominal: int) -> str:
    if nominal >= 100:
        return str(nominal // 100)
    return str(nominal / 100)


def main():
    cents = to_cents(input("Введіть суму: "))
    parts = split_amount(cents)

    banknotes_count = sum(parts.get(nominal, 0) for nominal in BANKNOTES)
    coins_count = sum(parts.get(nominal, 0) for nominal in COINS)

    print("Кількість банкнот:", banknotes_count)
    print("Кількість монет:", coins_count)
    print("Склад суми:")
    for nominal, count in parts.items():
        print(f"{count} x {format_nominal(nominal)}")


if __name__ == "__main__":
    main()
