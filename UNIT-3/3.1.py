# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 3
# Question    : 3.1 - Multi-Account Banking Application


class BankAccount:
    total_accounts = 0      # class variable
    interest_rate = 4.0     # class variable (% per year)

    def __init__(self, account_number, holder, balance=0.0):
        self._account_number = account_number   # protected
        self.holder = holder
        self.__balance = balance                # private
        self.history = [f"Account opened with {balance:.2f}"]
        BankAccount.total_accounts += 1

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return False
        if amount > self.__balance:   # overdraft protection
            print("Insufficient balance. Overdraft not allowed.")
            self.history.append(f"Failed withdrawal of {amount:.2f}")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")
        return True

    def transfer(self, other, amount):
        if other is self:
            print("Cannot transfer to the same account.")
            return False
        if self.withdraw(amount):
            other.deposit(amount)
            self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
            other.history.append(f"Received {amount:.2f} from {self._account_number}")
            return True
        return False

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            print("Rate cannot be negative.")
        else:
            cls.interest_rate = rate
            print("Interest rate updated.")

    @staticmethod
    def is_valid_account_number(number):
        """A valid account number has exactly 6 digits."""
        return len(number) == 6 and number.isdecimal()


accounts = {}


def read_amount(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter a valid number.")


def find_account(prompt="Enter account number: "):
    account = accounts.get(input(prompt).strip())
    if account is None:
        print("Account not found.")
    return account


while True:
    print("\n===== BANKING MENU =====")
    print("1. Create account      2. Deposit")
    print("3. Withdraw            4. Transfer")
    print("5. Account details     6. Update interest rate")
    print("7. Exit")
    choice = input("Enter your choice (1-7): ").strip()

    if choice == "1":
        number = input("New 6-digit account number: ").strip()
        if not BankAccount.is_valid_account_number(number):
            print("Invalid account number.")
        elif number in accounts:
            print("Account number already exists.")
        else:
            holder = input("Account holder name: ").strip()
            balance = read_amount("Opening balance: ")
            if balance < 0:
                print("Opening balance cannot be negative.")
            else:
                accounts[number] = BankAccount(number, holder, balance)
                print("Account created.")

    elif choice in ("2", "3"):
        account = find_account()
        if account:
            amount = read_amount("Amount: ")
            action = account.deposit if choice == "2" else account.withdraw
            if action(amount):
                print(f"Done. New balance: {account.get_balance():.2f}")

    elif choice == "4":
        sender = find_account("From account: ")
        if sender:
            receiver = find_account("To account: ")
            if receiver and sender.transfer(receiver, read_amount("Amount: ")):
                print("Transfer successful.")

    elif choice == "5":
        account = find_account()
        if account:
            print("Holder        :", account.holder)
            print(f"Balance       : {account.get_balance():.2f}")
            print(f"Interest rate : {BankAccount.interest_rate}%")
            print("Total accounts:", BankAccount.total_accounts)
            print("Transaction history:")
            for entry in account.history:
                print("  -", entry)

    elif choice == "6":
        BankAccount.update_interest_rate(read_amount("New interest rate (%): "))

    elif choice == "7":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")