class BankAccount:
    def __init__(self, owner: str, account_number: str, balance: float = 0):
        if balance < 0:
            raise ValueError("Початковий баланс не може бути від'ємним")
        self.owner = owner
        self.account_number = account_number
        self._balance = balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            print("Сума має бути додатною")
            return False
        self._balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            print("Сума має бути додатною")
            return False
        if amount > self._balance:
            print("Недостатньо коштів на рахунку")
            return False
        self._balance -= amount
        return True

    def transfer(self, other_account: "BankAccount", amount: float) -> bool:
        if other_account.account_number == self.account_number:
            print("Не можна переказати кошти на той самий рахунок")
            return False
        if not self.withdraw(amount):
            return False
        return other_account.deposit(amount)

    def get_balance(self) -> float:
        return self._balance

    def __str__(self) -> str:
        return (
            f"Рахунок {self.account_number}, власник: {self.owner}, "
            f"баланс: {self._balance:.2f}"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.account_number == other.account_number

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self._balance < other._balance


class SavingsAccount(BankAccount):
    def __init__(
        self,
        owner: str,
        account_number: str,
        balance: float = 0,
        interest_rate: float = 0,
    ):
        if interest_rate < 0:
            raise ValueError("Відсоткова ставка не може бути від'ємною")
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self) -> None:
        self._balance += self._balance * self.interest_rate / 100


class BusinessAccount(BankAccount):
    def __init__(
        self,
        owner: str,
        account_number: str,
        balance: float = 0,
        credit_limit: float = 0,
    ):
        if credit_limit < 0:
            raise ValueError("Кредитний ліміт не може бути від'ємним")
        super().__init__(owner, account_number, balance)
        self._credit_limit = credit_limit

    def set_credit_limit(self, credit_limit: float) -> bool:
        if credit_limit < 0:
            print("Кредитний ліміт не може бути від'ємним")
            return False
        if self._balance + credit_limit < 0:
            print("Кредитний ліміт не може бути меншим за поточний борг")
            return False
        self._credit_limit = credit_limit
        return True

    def pay(self, amount: float) -> bool:
        if amount <= 0:
            print("Сума має бути додатною")
            return False
        if amount > self._balance + self._credit_limit:
            print("Перевищено доступний кредитний ліміт")
            return False
        self._balance -= amount
        return True


def main():
    ivan = BankAccount("Іван", "UA001", 1000)
    olha = BankAccount("Ольга", "UA002", 500)
    savings = SavingsAccount("Петро", "UA003", 2000, interest_rate=5)
    business = BusinessAccount("ТОВ Ромашка", "UA004", 300, credit_limit=1000)
    accounts = [ivan, olha, savings, business]

    print("--- Створені рахунки ---")
    for account in accounts:
        print(account)

    print("\n--- Поповнення: Іван +200 ---")
    ivan.deposit(200)
    print(ivan)

    print("\n--- Зняття: Ольга -100 ---")
    olha.withdraw(100)
    print(olha)

    print("\n--- Переказ: Іван -> Ольга 300 ---")
    ivan.transfer(olha, 300)
    print(ivan)
    print(olha)

    print("\n--- Нарахування відсотків: 5% ---")
    savings.add_interest()
    print(savings)

    print("\n--- Платіж у кредит: 800 ---")
    business.pay(800)
    print(business)

    print("\n--- Порівняння рахунків ---")
    print("Іван == Ольга:", ivan == olha)
    print("Іван == рахунок з тим самим номером:", ivan == BankAccount("Іван", "UA001"))
    print("Іван < Ольга:", ivan < olha)
    print("Іван > Ольга:", ivan > olha)
    print("Рахунки за зростанням балансу:")
    for account in sorted(accounts):
        print(account)

    print("\n--- Заборонені дії ---")
    print("Поповнення на 0:")
    ivan.deposit(0)
    print("Поповнення на -50:")
    ivan.deposit(-50)
    print("Зняття понад баланс:")
    ivan.withdraw(10000)
    print("Переказ понад баланс:")
    ivan.transfer(olha, 10000)
    print("Переказ на той самий рахунок:")
    ivan.transfer(ivan, 100)
    print("Платіж понад кредитний ліміт:")
    business.pay(5000)
    print("Кредитний ліміт, менший за борг:")
    business.set_credit_limit(100)
    print("Рахунок з від'ємним балансом:")
    try:
        BankAccount("Марія", "UA005", -100)
    except ValueError as error:
        print(error)

    print("\n--- Підсумковий стан ---")
    for account in accounts:
        print(account)


if __name__ == "__main__":
    main()
