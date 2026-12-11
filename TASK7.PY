from abc import ABC, abstractmethod

class Account(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass
class BankAccount(Account):
    bank_name = "ABC Bank"
    total_accounts = 0
    def __init__(self, account_number, owner_name, balance):
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number")
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance
        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, value):

        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError("Balance must be numeric")

        if value < 0:
            raise ValueError("Balance cannot be negative")

        self.__balance = value
    def deposit(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print(" Amount must be numeric.")
            return
        if amount <= 0:
            print(" Amount must be greater than zero.")
            return
        print(f"Depositing {amount} EGP...")

        self.balance = self.balance + amount

        print("Deposit successful.")
        print(f"Current Balance: {self.balance} EGP")

    def withdraw(self, amount):

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Withdrawal failed: Amount must be numeric.")
            return

        if amount <= 0:
            print("Withdrawal failed: Amount must be greater than zero.")
            return

        print(f"Withdrawing {amount} EGP...")

        if amount > self.balance:
            print("Withdrawal failed: Insufficient balance.")
            return

        self.balance = self.balance - amount

        print("Withdrawal successful.")
        print(f"Current Balance: {self.balance} EGP")

    def display_info(self):

        print("\n========== Account Information ==========")
        print(f"Bank Name: {BankAccount.bank_name}")
        print(f"Account Owner: {self.owner_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Current Balance: {self.balance} EGP")
        print("=========================================")

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @classmethod
    def change_bank_name(cls, new_name):

        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Bank name cannot be empty")

        cls.bank_name = new_name.strip()

    @staticmethod
    def validate_account_number(account_number):

        return (
            isinstance(account_number, str)
            and len(account_number) == 10
            and account_number.isdigit()
        )

print("\n========== Creating Bank Accounts ==========")
account1 = BankAccount("1234567890", "Ahmed Ali", 5000)
account2 = BankAccount("1234567891", "Sara Hassan", 8000)
account3 = BankAccount("1234567892", "Omar Mohamed", 3000)

print("Three accounts created successfully.")
print("\n========== Testing Negative Initial Balance ==========")

try:
    account4 = BankAccount("1234567893", "Mona Ali", -1000)
except ValueError as error:
    print("Account creation failed:", error)
print("\n========== Testing Invalid Account Number ==========")

try:
    account5 = BankAccount("12345", "Khaled Ahmed", 2000)
except ValueError as error:
    print("Account creation failed:", error)

print("\n========== Testing Deposits ==========")

account1.deposit(1000)
account1.deposit(-500)
print("\n========== Testing Withdrawals ==========")

account1.withdraw(1500)
account1.withdraw(7000)
print("\n========== Testing Getter ==========")

print("Account Balance:", account1.balance)
print("\n========== Testing Setter ==========")

try:
    account1.balance = -2000
except ValueError as error:
    print("Invalid balance:", error)
print("\n========== Changing Bank Name ==========")

BankAccount.change_bank_name("National Bank")

account1.display_info()
account2.display_info()
account3.display_info()

print("\n========== Testing Account Number Validation ==========")

print("Valid Number:", BankAccount.validate_account_number("1234567890"))
print("Invalid Number:", BankAccount.validate_account_number("12345"))
print("\n========== Testing Abstract Class ==========")

try:
    account = Account()
except TypeError as error:
    print("Cannot create Account object:", error)
print("\n========== Final Report ==========")
print("Total Accounts:", BankAccount.get_total_accounts())
