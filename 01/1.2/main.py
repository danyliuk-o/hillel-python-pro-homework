def check_username(username: str) -> list[str]:
    errors = []
    if len(username) < 5:
        errors.append("Ім'я користувача має містити щонайменше 5 символів")
    if username[:1].isdigit():
        errors.append("Ім'я користувача не може починатися з числа")
    if " " in username:
        errors.append("Ім'я користувача не може містити пробіли")
    return errors


def check_email(email: str) -> list[str]:
    errors = []
    if email.count("@") != 1:
        errors.append("Електронна адреса має містити рівно 1 символ @")
    return errors


def check_age(age: str) -> list[str]:
    errors = []
    if not age.isdecimal():
        errors.append("Вік має складатися тільки з цифр")
    elif int(age) < 16:
        errors.append("Вік має бути не менший за 16")
    return errors


def check_password(password: str) -> list[str]:
    errors = []
    if len(password) < 8:
        errors.append("Пароль має містити щонайменше 8 символів")
    if " " in password:
        errors.append("Пароль не може містити пробіли")
    if len(set(password)) == 1:
        errors.append("Пароль не може складатися з одного й того ж символу")
    return errors


def main():
    username = input("Введіть ім'я користувача: ")
    email = input("Введіть електронну адресу: ")
    age = input("Введіть вік: ")
    password = input("Введіть пароль: ")

    errors = (
        check_username(username)
        + check_email(email)
        + check_age(age)
        + check_password(password)
    )

    if errors:
        print("Дані невалідні:")
        for error in errors:
            print("-", error)
    else:
        print("Дані валідні")


if __name__ == "__main__":
    main()
