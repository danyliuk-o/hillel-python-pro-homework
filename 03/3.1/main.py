import copy
import re
from functools import total_ordering
from typing import Any


class Validated:
    def __init__(self, label):
        self.label = label

    def __set_name__(self, owner, name):
        self.storage_name = f"_{name}"

    def __get__(self, instance, owner=None) -> Any:
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance, value):
        setattr(instance, self.storage_name, self.validate(value))

    def validate(self, value):
        raise NotImplementedError


class NonEmptyString(Validated):
    def validate(self, value):
        if not isinstance(value, str):
            raise TypeError(f"{self.label}: значення має бути рядком")
        if not value.strip():
            raise ValueError(f"{self.label}: значення не може бути порожнім")
        return value.strip()


class IntRange(Validated):
    def __init__(self, label: str, minimum: int, maximum: int | None = None):
        super().__init__(label)
        self.minimum = minimum
        self.maximum = maximum

    def validate(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{self.label} має бути цілим числом")
        if value < self.minimum or (self.maximum is not None and value > self.maximum):
            upper = f" до {self.maximum}" if self.maximum is not None else " і більше"
            raise ValueError(f"{self.label} має бути від {self.minimum}{upper}")
        return value


class Age(IntRange):
    def __init__(self):
        super().__init__("Вік", 1, 120)


class Email(Validated):
    PATTERN = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")

    def __init__(self):
        super().__init__("Email")

    def validate(self, value):
        if not isinstance(value, str):
            raise TypeError("Email має бути рядком")
        if not self.PATTERN.fullmatch(value):
            raise ValueError(f"Некоректний email: {value}")
        return value


class AverageGrade(Validated):
    def __init__(self):
        super().__init__("Середній бал")

    def validate(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Середній бал має бути числом")
        if not 0 <= value <= 100:
            raise ValueError("Середній бал має бути від 0 до 100")
        return float(value)


class HourlyRate(Validated):
    def __init__(self):
        super().__init__("Погодинна ставка")

    def validate(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Погодинна ставка має бути числом")
        if value <= 0:
            raise ValueError("Погодинна ставка має бути більшою за нуль")
        return float(value)


class Person:
    first_name = NonEmptyString("Ім'я")
    last_name = NonEmptyString("Прізвище")
    age = Age()
    email = Email()

    def __init__(self, first_name: str, last_name: str, age: int, email: str):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def __str__(self) -> str:
        return f"{self.full_name}, {self.age} р., {self.email}"


@total_ordering
class Student(Person):
    group_number = NonEmptyString("Номер групи")
    average_grade = AverageGrade()

    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        group_number: str,
        courses: list[str] | None = None,
        average_grade: float = 0,
    ):
        super().__init__(first_name, last_name, age, email)
        self.group_number = group_number
        self.courses = courses if courses is not None else []
        self.average_grade = average_grade

    @property
    def courses(self) -> list[str]:
        return self._courses

    @courses.setter
    def courses(self, value: list[str]) -> None:
        if not isinstance(value, list):
            raise TypeError("Список курсів має бути списком")
        if not all(isinstance(course, str) and course.strip() for course in value):
            raise ValueError("Назва курсу має бути непорожнім рядком")
        self._courses = list(value)

    def __str__(self) -> str:
        courses = ", ".join(self.courses) or "немає"
        return (
            f"Студент: {super().__str__()}, група: {self.group_number}, "
            f"курси: {courses}, середній бал: {self.average_grade:.1f}"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade == other.average_grade

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade < other.average_grade


@total_ordering
class Teacher(Person):
    specialization = NonEmptyString("Спеціалізація")
    experience = IntRange("Досвід роботи (роки)", 0, 70)
    hourly_rate = HourlyRate()

    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        specialization: str,
        experience: int,
        hourly_rate: float,
    ):
        super().__init__(first_name, last_name, age, email)
        self.specialization = specialization
        self.experience = experience
        self.hourly_rate = hourly_rate

    def __str__(self) -> str:
        return (
            f"Викладач: {super().__str__()}, спеціалізація: {self.specialization}, "
            f"досвід: {self.experience} р., ставка: {self.hourly_rate:.2f}/год"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience == other.experience

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience < other.experience


class Administrator(Person):
    position = NonEmptyString("Посада")
    access_level = IntRange("Рівень доступу", 1, 5)

    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        position: str,
        access_level: int,
    ):
        super().__init__(first_name, last_name, age, email)
        self.position = position
        self.access_level = access_level

    def __str__(self) -> str:
        return (
            f"Адміністратор: {super().__str__()}, посада: {self.position}, "
            f"рівень доступу: {self.access_level}"
        )


class Prototype:
    def clone(self):
        return copy.deepcopy(self)


class CourseTemplate(Prototype):
    name = NonEmptyString("Назва курсу")
    hours = IntRange("Кількість годин", 1)

    def __init__(self, name: str, hours: int, topics: list[str]):
        self.name = name
        self.hours = hours
        self.topics = topics

    def __str__(self) -> str:
        return f"Курс {self.name} ({self.hours} год): {', '.join(self.topics)}"


class StudyGroup(Prototype):
    number = NonEmptyString("Номер групи")

    def __init__(self, number: str, students: list[Student]):
        self.number = number
        self.students = students

    def __str__(self) -> str:
        names = ", ".join(student.full_name for student in self.students) or "немає"
        return f"Група {self.number}: {names}"


class CurriculumPlan(Prototype):
    title = NonEmptyString("Назва плану")

    def __init__(self, title: str, courses: list[CourseTemplate]):
        self.title = title
        self.courses = courses

    def __str__(self) -> str:
        names = ", ".join(course.name for course in self.courses) or "немає"
        return f"План {self.title}: {names}"


def try_create(description, cls, *args):
    try:
        cls(*args)
    except (TypeError, ValueError) as error:
        print(f"{description}: {type(error).__name__}: {error}")
    else:
        print(f"{description}: виключення не виникло")


def main():
    print("--- Створення об'єктів ---")
    anna = Student(
        "Анна", "Коваль", 20, "anna@example.com", "PY-21", ["Python", "SQL"], 92.5
    )
    oleh = Student("Олег", "Бондар", 22, "oleh@example.com", "PY-21", ["Python"], 78)
    ivan = Teacher("Іван", "Петренко", 40, "ivan@example.com", "Python", 12, 500)
    maria = Teacher("Марія", "Шевчук", 35, "maria@example.com", "SQL", 7, 450)
    admin = Administrator("Ольга", "Мельник", 45, "olha@example.com", "Директор", 5)
    for person in (anna, oleh, ivan, maria, admin):
        print(person)

    print("\n--- Порівняння ---")
    print("Анна > Олег (за середнім балом):", anna > oleh)
    print("Іван > Марія (за досвідом):", ivan > maria)
    print("Студенти за зростанням бала:", [s.first_name for s in sorted([anna, oleh])])
    print(
        "Викладачі за зростанням досвіду:",
        [t.first_name for t in sorted([ivan, maria])],
    )
    try:
        print(anna < ivan)
    except TypeError as error:
        print(f"Порівняння студента з викладачем: TypeError: {error}")

    print("\n--- Невалідні дані ---")
    try_create("Порожнє ім'я", Person, "  ", "Коваль", 20, "a@b.com")
    try_create("Ім'я не рядок", Person, 123, "Коваль", 20, "a@b.com")
    try_create("Вік поза межами", Person, "Анна", "Коваль", 200, "a@b.com")
    try_create("Вік не число", Person, "Анна", "Коваль", "20", "a@b.com")
    try_create("Некоректний email", Person, "Анна", "Коваль", 20, "bad@")
    try_create("Середній бал > 100", Student, "А", "К", 20, "a@b.com", "G1", [], 150)
    try_create("Середній бал не число", Student, "А", "К", 20, "a@b.com", "G1", [], "5")
    try_create("Курси не список", Student, "А", "К", 20, "a@b.com", "G1", "Python")
    try_create("Порожня назва курсу", Student, "А", "К", 20, "a@b.com", "G1", [""])
    try_create("Від'ємна ставка", Teacher, "І", "П", 40, "a@b.com", "Python", 5, -10)
    try_create("Ставка не число", Teacher, "І", "П", 40, "a@b.com", "Python", 5, "100")
    try_create("Від'ємний досвід", Teacher, "І", "П", 40, "a@b.com", "Python", -1, 100)
    try_create(
        "Рівень доступу 9", Administrator, "О", "М", 45, "a@b.com", "Директор", 9
    )

    print("\n--- Невалідна зміна існуючого об'єкта ---")
    try:
        anna.average_grade = -5
    except ValueError as error:
        print(f"ValueError: {error}")
    print("Бал після невдалої зміни:", anna.average_grade)

    print("\n--- Prototype: група ---")
    group = StudyGroup("PY-21", [anna, oleh])
    group_copy = group.clone()
    group_copy.number = "PY-22"
    group_copy.students[0].first_name = "Світлана"
    group_copy.students.pop()
    print("Оригінал:", group)
    print("Копія:   ", group_copy)
    assert group.students[0] is not group_copy.students[0]
    assert group.number == "PY-21" and anna.first_name == "Анна"

    print("\n--- Prototype: шаблон курсу ---")
    course = CourseTemplate("Python", 80, ["Основи", "ООП"])
    course_copy = course.clone()
    course_copy.name = "Python Advanced"
    course_copy.topics.append("Дескриптори")
    print("Оригінал:", course)
    print("Копія:   ", course_copy)
    assert course.topics == ["Основи", "ООП"]

    print("\n--- Prototype: навчальний план ---")
    plan = CurriculumPlan("Backend", [course, CourseTemplate("SQL", 40, ["SELECT"])])
    plan_copy = plan.clone()
    plan_copy.title = "Backend 2"
    plan_copy.courses[0].topics.append("Тести")
    plan_copy.courses.pop()
    print("Оригінал:", plan)
    print("Копія:   ", plan_copy)
    print("Теми першого курсу в оригіналі:", plan.courses[0].topics)
    assert plan.courses[0].topics == ["Основи", "ООП"]
    assert len(plan.courses) == 2

    print("\n--- Невалідна зміна копії ---")
    try:
        group_copy.number = ""
    except ValueError as error:
        print(f"ValueError: {error}")

    print("\nКопії незалежні від оригіналів")


if __name__ == "__main__":
    main()
