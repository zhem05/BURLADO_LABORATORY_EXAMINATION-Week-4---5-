from LABEXAM import BankAccount

def create_account():
    print("\n--- CREATE NEW ACCOUNT ---")
    try:
        name = input("Enter account name: ")
        acc_num = input("Enter account number: ")
        print("Account successfully created!\n")
        return BankAccount(name, acc_num)
    except Exception as e:
        print("Error creating account:", e)
        return None


def authorize(account):
    print("\n--- ACCOUNT LOGIN ---")
    try:
        name = input("Enter account name: ")
        acc_num = input("Enter account number: ")

        if name == account.name and acc_num == account.account_number:
            print("Authorization successful!\n")
            return True
        else:
            print("Authorization failed! Wrong name or account number.")
            return False

    except Exception as e:
        print("Authorization error:", e)
        return False

# Main menu loop
def account_menu(account):
    while True:
        print("\n--- MENU ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Withdraw (with fee)")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Select an option: ")

        try:
            # DEPOSIT
            if choice == "1":
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)

            # WITHDRAW NO FEE
            elif choice == "2":
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)

            # WITHDRAW WITH AUTOMATIC FEE
            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw_with_fee(amount)

            # CHECK BALANCE
            elif choice == "4":
                account.show_balance()

            elif choice == "5":
                print("Exiting account menu...")
                break

            else:
                print("Invalid option. Try again.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")
        except Exception as e:
            print("Unexpected error:", e)

# Main function to run the Bank Account Simulator.
if __name__ == "__main__":
    print("=== BANK ACCOUNT SIMULATOR ===")

    account = None

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Create Account")
        print("2. Access Account")
        print("3. Exit Program")

        main_choice = input("Choose an option: ")

        if main_choice == "1":
            account = create_account()

        elif main_choice == "2":
            if account:
                if authorize(account):
                    account_menu(account)
            else:
                print("No account exists yet! Please create one first.")

        elif main_choice == "3":
            print("Program Ended. Goodbye!")
            break

        else:
            print("Invalid option. Try again.")
