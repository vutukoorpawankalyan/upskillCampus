class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def display(self):
        print("\n===== ACCOUNT DETAILS =====")
        print("Account Number :", self.account_number)
        print("Account Holder :", self.name)
        print("Current Balance: ₹", self.balance)


print("===== BANKING INFORMATION SYSTEM =====")

account_number = input("Enter Account Number: ")
name = input("Enter Account Holder Name: ")
opening_balance = float(input("Enter Opening Balance: "))

account = BankAccount(account_number, name, opening_balance)

while True:
    print("\n========== MENU ==========")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. View Account Details")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: ₹"))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: ₹"))
        account.withdraw(amount)

    elif choice == "3":
        print(f"Current Balance: ₹{account.balance}")

    elif choice == "4":
        account.display()

    elif choice == "5":
        print("\nThank you for using the Banking Information System.")
        break

    else:
        print("Invalid choice! Please try again.")
