from datetime import datetime

class Amount:
    def __init__(self, amount, transaction_type):
        self.amount = amount
        self.timestamp = datetime.now()
        self.transaction_type = transaction_type.upper()

    def __str__(self):
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] {self.transaction_type}: ${self.amount:.2f}"


class PersonalAccount:
    def __init__(self, account_number, account_holder):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = 0.0
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive")
            return
        self.transactions.append(Amount(amount, "DEPOSIT"))
        self.balance += amount
        print(f"Deposited ${amount:.2f}. Balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive")
            return
        if amount > self.balance:
            print("Insufficient balance")
            return
        self.transactions.append(Amount(amount, "WITHDRAWAL"))
        self.balance -= amount
        print(f"Withdrew ${amount:.2f}. Balance: ${self.balance:.2f}")

    def print_transaction_history(self):
        if not self.transactions:
            print("No transactions yet")
        for t in self.transactions:
            print(t)

    def get_balance(self):
        return self.balance

    def get_account_number(self):
        return self.account_number

    def set_account_number(self, number):
        self.account_number = number

    def get_account_holder(self):
        return self.account_holder

    def set_account_holder(self, name):
        self.account_holder = name

    def __str__(self):
        return f"Account {self.account_number} - {self.account_holder}, Balance: ${self.balance:.2f}"

    def __add__(self, amount):
        self.deposit(amount)
        return self

    def __sub__(self, amount):
        self.withdraw(amount)
        return self


if __name__ == "__main__":
    account = PersonalAccount(12345, "John Doe")
    print(account)
    account.deposit(500)
    account + 200
    account.withdraw(100)
    account - 50
    print(f"Balance: ${account.get_balance():.2f}")
    account.print_transaction_history()
