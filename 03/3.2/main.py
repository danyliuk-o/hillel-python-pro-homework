from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def get_amount(self) -> float:
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass

    @abstractmethod
    def process(self) -> str:
        pass


class BasicPayment(Payment):
    def __init__(self, amount: float):
        self.amount = amount

    def get_amount(self) -> float:
        return self.amount

    def get_description(self) -> str:
        return "Платіж"

    def process(self) -> str:
        return f"{self.get_description()}: {self.get_amount():.2f} грн"


class PaymentDecorator(Payment):
    def __init__(self, payment: Payment):
        self.payment = payment

    def get_amount(self) -> float:
        return self.payment.get_amount()

    def get_description(self) -> str:
        return self.payment.get_description()

    def process(self) -> str:
        return self.payment.process()


class AmountDecorator(PaymentDecorator):
    def process(self) -> str:
        self.payment.process()
        return f"{self.get_description()}: {self.get_amount():.2f} грн"


class CommissionDecorator(AmountDecorator):
    def get_amount(self) -> float:
        return self.payment.get_amount() * 1.02

    def get_description(self) -> str:
        return self.payment.get_description() + " + комісія 2%"


class TaxDecorator(AmountDecorator):
    def get_amount(self) -> float:
        return self.payment.get_amount() * 1.05

    def get_description(self) -> str:
        return self.payment.get_description() + " + податок 5%"


class InsuranceDecorator(AmountDecorator):
    def get_amount(self) -> float:
        return self.payment.get_amount() + 20

    def get_description(self) -> str:
        return self.payment.get_description() + " + страхування 20 грн"


class LoggingDecorator(PaymentDecorator):
    def process(self) -> str:
        print("[LOG] Початок обробки платежу")
        result = self.payment.process()
        print(f"[LOG] {result}")
        return result


class NotificationDecorator(PaymentDecorator):
    def process(self) -> str:
        result = self.payment.process()
        print(f"Повідомлення: платіж на {self.get_amount():.2f} грн оброблено")
        return result


def main():
    payment = BasicPayment(1000)
    payment = CommissionDecorator(payment)
    payment = TaxDecorator(payment)
    payment = InsuranceDecorator(payment)
    payment = LoggingDecorator(payment)
    payment = NotificationDecorator(payment)
    payment.process()

    print("\nЗалежність суми від порядку декораторів:")

    first = InsuranceDecorator(TaxDecorator(CommissionDecorator(BasicPayment(1000))))
    print(f"комісія, податок, страхування: {first.get_amount():.2f} грн")

    second = TaxDecorator(InsuranceDecorator(CommissionDecorator(BasicPayment(1000))))
    print(f"комісія, страхування, податок: {second.get_amount():.2f} грн")

    third = TaxDecorator(CommissionDecorator(InsuranceDecorator(BasicPayment(1000))))
    print(f"страхування, комісія, податок: {third.get_amount():.2f} грн")


if __name__ == "__main__":
    main()
