
class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, acc_no, name, balance=0):
        if acc_no in self.accounts:
            print("Account already exists!")
        else:
            self.accounts[acc_no] = {
                "name": name,
                "balance": balance
            }
            print("Account created successfully!")

    def deposit(self, acc_no, amount):
        if acc_no in self.accounts:
            if amount > 0:
                self.accounts[acc_no]["balance"] += amount
                print("Amount deposited successfully!")
            else:
                print("Enter a valid amount.")
        else:
            print("Account not found!")

    def withdraw(self, acc_no, amount):
        if acc_no in self.accounts:
            if amount <= 0:
                print("Enter a valid amount.")
            elif amount <= self.accounts[acc_no]["balance"]:
                self.accounts[acc_no]["balance"] -= amount
                print("Amount withdrawn successfully!")
            else:
                print("Insufficient balance!")
        else:
            print("Account not found!")

    def check_balance(self, acc_no):
        if acc_no in self.accounts:
            print("Account Holder:", self.accounts[acc_no]["name"])
            print("Balance: Rs.", self.accounts[acc_no]["balance"])
        else:
            print("Account not found!")

    def display_accounts(self):
        if not self.accounts:
            print("No accounts available.")
        else:
            print("\n--- All Bank Accounts ---")
            for acc_no, details in self.accounts.items():
                print("Account Number:", acc_no)
                print("Account Holder:", details["name"])
                print("Balance: Rs.", details["balance"])
                print("------------------------")


bank = Bank()

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Display All Accounts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        acc_no = input("Enter account number: ")
        name = input("Enter account holder name: ")
        balance = float(input("Enter initial deposit: "))
        if balance < 0:
            print("Initial deposit cannot be negative.")
        else:
            bank.create_account(acc_no, name, balance)

    elif choice == "2":
        acc_no = input("Enter account number: ")
        amount = float(input("Enter deposit amount: "))
        bank.deposit(acc_no, amount)

    elif choice == "3":
        acc_no = input("Enter account number: ")
        amount = float(input("Enter withdrawal amount: "))
        bank.withdraw(acc_no, amount)

    elif choice == "4":
        acc_no = input("Enter account number: ")
        bank.check_balance(acc_no)

    elif choice == "5":
        bank.display_accounts()

    elif choice == "6":
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid choice! Please try again.")
