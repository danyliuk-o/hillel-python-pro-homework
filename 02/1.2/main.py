class Product:
    CATEGORIES = ("Electronics", "Clothing", "Food", "Books")

    def __init__(self, name: str, price: float, quantity: int, category: str):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Назва не може бути порожньою")
        self._name = value

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._price = value

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        if value < 0:
            raise ValueError("Кількість не може бути від'ємною")
        self._quantity = value

    @property
    def category(self) -> str:
        return self._category

    @category.setter
    def category(self, value: str) -> None:
        if value not in self.CATEGORIES:
            categories = ", ".join(self.CATEGORIES)
            raise ValueError(f"Категорія має бути однією з: {categories}")
        self._category = value

    def increase_stock(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Кількість має бути додатною")
        self.quantity += amount

    def decrease_stock(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Кількість має бути додатною")
        if amount > self.quantity:
            raise ValueError("Недостатньо товару на складі")
        self.quantity -= amount

    def calculate_total_value(self) -> float:
        return self.price * self.quantity

    def __str__(self) -> str:
        return (
            f"Товар: {self.name}, категорія: {self.category}, "
            f"ціна: {self.price:.2f}, кількість: {self.quantity}"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.category == other.category

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __add__(self, other: object) -> Product:
        if not isinstance(other, Product):
            return NotImplemented
        if self != other:
            raise ValueError("Об'єднати можна лише однакові товари")
        self.quantity += other.quantity
        return self

    def __mul__(self, factor: int) -> Product:
        if not isinstance(factor, int):
            return NotImplemented
        self.quantity *= factor
        return self
