class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._currency = "UAH"
        self.__balance = None
        self.balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Баланс має бути числом.")
        if value < 0:
            raise ValueError("Баланс не може бути від'ємним.")
        self.__balance = value

    @property
    def account_info(self):
        return f"Власник: {self.owner}, Баланс: {self.__balance} {self._currency}"

def main():
    acc = BankAccount("Олексій", 1000)
    print(acc.account_info)

    try:
        acc.balance = -500
    except ValueError as e:
        print(f"Перехоплено ValueError: {e}")

    try:
        acc.balance = "тисяча"
    except TypeError as e:
        print(f"Перехоплено TypeError: {e}")

    try:
        print(acc.__balance)
    except AttributeError as e:
        print(f"Перехоплено AttributeError: {e}")

    print(f"Доступ через name mangling: {acc._BankAccount__balance}")

if __name__ == "__main__":
    main()