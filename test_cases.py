from personal_account import PersonalAccount

account = PersonalAccount(1001, "Alice")
account.deposit(1000)
assert account.get_balance() == 1000
account.withdraw(400)
assert account.get_balance() == 600
account.withdraw(700)
assert account.get_balance() == 600
account + 200
assert account.get_balance() == 800
account - 300
assert account.get_balance() == 500
account.print_transaction_history()
print("All tests passed!")
