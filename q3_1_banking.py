# Name: sazia parveen
# Roll Number: RU-25-11319
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 8 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(opening_balance)    # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with {opening_balance:.2f}")

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
            return False
        if amount > self.__balance:          # overdraft protection
            print("Insufficient funds. Overdraft not allowed.")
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
            self.history[-1] = f"Transferred {amount:.2f} to {other.account_number}"
            other.history[-1] = f"Received {amount:.2f} from {self.account_number}"
            return True
        return False

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self.history.append(f"Interest added {interest:.2f}")

    def show_history(self):
        print(f"\nTransaction history for {self.account_number}:")
        for i, entry in enumerate(self.history, 1):
            print(f"  {i}. {entry}")

    def __str__(self):
        return f"{self.account_number} | {self.holder} | Balance: {self.__balance:.2f}"

    @classmethod
    def set_interest_rate(cls, new_rate):
        if new_rate < 0:
            print("Rate cannot be negative.")
            return
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 8


accounts = {}


def find_account(prompt="Enter account number: "):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        print("Account not found.")
    return acc


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Invalid amount.")
        return None


def main():
    while True:
        print("\n===== BANKING SYSTEM =====")
        print("1. Create account      2. Deposit        3. Withdraw")
        print("4. Transfer            5. Show account   6. Transaction history")
        print("7. Change interest rate  8. Add interest   9. Bank summary   10. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            number = input("New 8-digit account number: ").strip()
            holder = input("Holder name: ").strip()
            amount = read_amount("Opening balance: ")
            if amount is None:
                continue
            if number in accounts:
                print("Account number already exists.")
                continue
            try:
                accounts[number] = BankAccount(number, holder, amount)
                print("Account created.")
            except ValueError as e:
                print("Error:", e)
        elif choice == "2":
            acc = find_account()
            if acc:
                amt = read_amount("Amount: ")
                if amt is not None and acc.deposit(amt):
                    print("Deposit successful.", acc)
        elif choice == "3":
            acc = find_account()
            if acc:
                amt = read_amount("Amount: ")
                if amt is not None and acc.withdraw(amt):
                    print("Withdrawal successful.", acc)
        elif choice == "4":
            src = find_account("From account: ")
            dst = find_account("To account  : ") if src else None
            if src and dst:
                amt = read_amount("Amount: ")
                if amt is not None and src.transfer(dst, amt):
                    print("Transfer successful.")
                    print(" ", src)
                    print(" ", dst)
        elif choice == "5":
            acc = find_account()
            if acc:
                print(acc)
        elif choice == "6":
            acc = find_account()
            if acc:
                acc.show_history()
        elif choice == "7":
            rate = read_amount("New interest rate (%): ")
            if rate is not None:
                BankAccount.set_interest_rate(rate)
                print(f"Interest rate is now {BankAccount.interest_rate}%")
        elif choice == "8":
            acc = find_account()
            if acc:
                acc.add_interest()
                print("Interest added.", acc)
        elif choice == "9":
            print(f"Total accounts: {BankAccount.total_accounts}")
            print(f"Interest rate : {BankAccount.interest_rate}%")
        elif choice == "10":
            print("Thank you for banking with us!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
