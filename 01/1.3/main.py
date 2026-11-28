def print_rectangle(h: int, w: int) -> None:
    for _ in range(h):
        print("*" * w)


def print_triangle(size: int) -> None:
    for i in range(1, size + 1):
        print("*" * i)


def print_inverted_triangle(size: int) -> None:
    for i in range(size, 0, -1):
        print("*" * i)


def print_hollow_square(size: int) -> None:
    for i in range(size):
        if i == 0 or i == size - 1:
            print("*" * size)
        else:
            print("*" + " " * (size - 2) + "*")


def main():
    h = int(input("Введіть висоту h: "))
    w = int(input("Введіть ширину w: "))
    print_rectangle(h, w)
    print()
    print_triangle(w)
    print()
    print_inverted_triangle(w)
    print()
    print_hollow_square(w)


if __name__ == "__main__":
    main()
