from abc import ABC, abstractmethod

class Logger:
    def log(self, message):
        print(f"[LOG]: {message}")

class PaymentProcessor(ABC):
    def __init__(self):
        self.logger = Logger()

    @property
    @abstractmethod
    def fee_percentage(self):
        pass

    @abstractmethod
    def process_payment(self, amount):
        pass

    def get_total_amount(self, amount):
        return amount + (amount * self.fee_percentage / 100)

class CreditCardProcessor(PaymentProcessor):
    @property
    def fee_percentage(self):
        return 2.5

    def process_payment(self, amount):
        total = self.get_total_amount(amount)
        self.logger.log(f"Списано {total} UAH через кредитну картку.")

class PayPalProcessor(PaymentProcessor):
    @property
    def fee_percentage(self):
        return 3.0

    def process_payment(self, amount):
        total = self.get_total_amount(amount)
        self.logger.log(f"Списано {total} UAH через PayPal.")

def main():
    try:
        p = PaymentProcessor()
    except TypeError as e:
        print(f"Помилка інстанціювання абстрактного класу:\n{e}\n")

    processors = [CreditCardProcessor(), PayPalProcessor()]
    for p in processors:
        p.process_payment(100)

if __name__ == "__main__":
    main()