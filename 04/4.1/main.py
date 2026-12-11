import re

PHONE_PATTERN = re.compile(
    r"""
    (?:\(\+?38\)|\+?38)?    # код країни: +38 або 38, у дужках чи без
    [ -]?
    0[569]\d                # код оператора
    [ -]?
    \d{3}
    [ -]?
    \d{2}
    [ -]?
    \d{2}
    """,
    re.VERBOSE | re.ASCII,
)


def is_valid_phone(number: str) -> bool:
    return PHONE_PATTERN.fullmatch(number) is not None


def main():
    phone_numbers = (
        "0964567654",
        "38 0976787654",
        "+380506780098",
        "096-456-76-54",
        "096 456 76 54",
        "(+38)0506780098",
        "44555",
        "196 4567654",
        "9964567654",
        "0864567654",
        "480976787654",
        "361976787654",
        "09645676544",
        "380976787654456",
        "+0964567654",
        "(+38)020-373-12-21",
        "(+37)0506780098",
    )

    for number in phone_numbers:
        status = "is correct" if is_valid_phone(number) else "is not correct"
        print(f'Number "{number}" {status}')


if __name__ == "__main__":
    main()
