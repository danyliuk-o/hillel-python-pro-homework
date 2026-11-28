def with_if(color: str) -> str:
    if color == "red":
        return "Зупинитися"
    elif color == "yellow":
        return "Очікувати або підготуватися"
    elif color == "green":
        return "Рух дозволено за умови безпеки"
    else:
        return "Невідомий сигнал"


def with_match(color: str) -> str:
    match color:
        case "red":
            return "Зупинитися"
        case "yellow":
            return "Очікувати або підготуватися"
        case "green":
            return "Рух дозволено за умови безпеки"
        case _:
            return "Невідомий сигнал"


def main():
    color = input("Введіть колір світлофора (red/yellow/green): ").strip().lower()
    print("if/elif/else:", with_if(color))
    print("match/case:  ", with_match(color))


if __name__ == "__main__":
    main()
