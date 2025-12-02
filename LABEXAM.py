class BankAccount:
    def __init__(self, name, account_number, balance=0.0):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    # Deposit
    def deposit(self, amount):
        try:
            if amount > 0:
                self.balance += amount
                print(f"Deposited: ₱{amount:.2f}")
            else:
                print("Deposit amount must be positive.")
        except Exception as e:
            print("Error during deposit:", e)

    # Withdraw (no fee)
    def withdraw(self, amount):
        try:
            if amount <= 0:
                print("Withdrawal amount must be positive.")
            elif amount > self.balance:
                print("Insufficient balance!")
            else:
                self.balance -= amount
                print(f"Withdrawn: ₱{amount:.2f}")
        except Exception as e:
            print("Error during withdrawal:", e)

    # Withdraw with fee
    def withdraw_with_fee(self, amount):
        FEE = 15  # automatic fixed fee
        try:
            total = amount + FEE

            if amount <= 0:
                print("Withdrawal amount must be positive.")
            elif total > self.balance:
                print(f"Insufficient balance! (₱{amount} + ₱{FEE} fee)")
            else:
                self.balance -= total
                print(f"Withdrawn: ₱{amount:.2f}")
                print(f"Fee applied: ₱{FEE:.2f}")
                print(f"Total deducted: ₱{total:.2f}")
        except Exception as e:
            print("Error during withdrawal with fee:", e)

    # Check the balance
    def show_balance(self):
        try:
            print(f"Current Balance: ₱{self.balance:.2f}")
        except Exception as e:
            print("Error showing balance:", e)

