class BankAccount:
    WITHDRAW_FEE = 15

    def __init__(self, name, account_number, balance=0.0):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    # deposit (kasi marami pera)
    def deposit(self, amount):
        try:
            if amount > 0:
                self.balance += amount
                print(f"Deposited: ₱{amount:.2f}")
            else:
                print("Deposit amount must be positive.")
        except Exception as e:
            print("Error during deposit:", e)

    # Withdraw naa naay automatic ₱15 fee
    def withdraw(self, amount):
        try:
            total = amount + self.WITHDRAW_FEE

            if amount <= 0:
                print("Withdrawal amount must be positive.")

            elif total > self.balance:
                print(f"Insufficient balance!")

            else:
                self.balance -= total
                print(f"Withdrawn: ₱{amount:.2f}")
                print(f"Fee deducted: ₱{self.WITHDRAW_FEE:.2f}")
                print(f"Total deducted: ₱{total:.2f}")

        except Exception as e:
            print("Error during withdrawal:", e)

    # Check na natin balance
    def show_balance(self):
        try:
            print(f"Current Balance: ₱{self.balance:.2f}")
        except Exception as e:
            print("Error showing balance:", e)
