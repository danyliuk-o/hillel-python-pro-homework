import math


class Sale:
    FIELDS = ("id", "product", "category", "quantity", "price", "status")
    STATUSES = ("completed", "cancelled", "pending")

    # кількість усіх спроб та успішно створених замовлень
    total_attempts = 0
    successful_sales = 0

    def __init__(self, row):
        Sale.total_attempts += 1

        # усі поля існують
        for field in self.FIELDS:
            if not row.get(field):
                raise ValueError(f"відсутнє поле '{field}'")

        sale_id = int(row["id"])
        quantity = int(row["quantity"])
        price = float(row["price"])

        # кількість - ціле число більше 0
        if quantity <= 0:
            raise ValueError("кількість має бути більшою за 0")
        # ціна - число більше 0
        if not math.isfinite(price) or price <= 0:
            raise ValueError("ціна має бути більшою за 0")
        # статус - один із трьох допустимих
        if row["status"] not in self.STATUSES:
            raise ValueError(f"недопустимий статус '{row['status']}'")

        self.id = sale_id
        self.product = row["product"]
        self.category = row["category"]
        self.quantity = quantity
        self.price = price
        self.status = row["status"]

        Sale.successful_sales += 1

    @property
    def revenue(self):
        return self.quantity * self.price
