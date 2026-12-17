
import json
import hashlib
import os
from datetime import datetime

ACCOUNT_FILE = "accounts.json"
TRANSACTION_FILE = "transactions.json"


# Hash PIN
def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()


# Load accounts
def load_accounts():
    with open(ACCOUNT_FILE, "r") as file:
        return json.load(file)


# Save accounts
def save_accounts(accounts):
    with open(ACCOUNT_FILE, "w") as file:
        json.dump(accounts, file, indent=4)


# Load transactions
def load_transactions():
    with open(TRANSACTION_FILE, "r") as file:
        return json.load(file)


# Save transactions
def save_transactions(transactions):
    with open(TRANSACTION_FILE, "w") as file:
        json.dump(transactions, file, indent=4)


# Initialize files
def initialize_files():

    if not os.path.exists(ACCOUNT_FILE):
        accounts = {
            "1001": {
                "name": "Ravi",
                "pin": hash_pin("1234"),
                "balance": 10000
            },
            "1002": {
                "name": "Sam",
                "pin": hash_pin("2222"),
                "balance": 15000
            }
        }
        save_accounts(accounts)

    if not os.path.exists(TRANSACTION_FILE):
        save_transactions([])


# Record transactions
def record_transaction(account, transaction_type, amount):

    transactions = load_transactions()

    transactions.append({
        "account": account,
        "type": transaction_type,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    save_transactions(transactions)


# Customer login
def customer_login():

    accounts = load_accounts()

    account_number = input("Enter account number: ")
    pin = input("Enter PIN: ")

    if account_number in accounts:
        if accounts[account_number]["pin"] == hash_pin(pin):
            print("\nWelcome", accounts[account_number]["name"])
            return account_number

    print("Invalid account number or PIN")
    return None


# Check balance
def check_balance(account_number):

    accounts = load_accounts()

    print("Available Balance:",
          accounts[account_number]["balance"])


# Deposit money
def deposit_money(account_number):

    accounts = load_accounts()

    try:
        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            print("Enter a valid amount")
            return

        accounts[account_number]["balance"] += amount
        save_accounts(accounts)

        record_transaction(account_number, "Deposit", amount)

        print("Amount deposited successfully")

    except ValueError:
        print("Enter a valid number")


# Withdraw money
def withdraw_money(account_number):

    accounts = load_accounts()

    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Enter a valid amount")

        elif amount > accounts[account_number]["balance"]:
            print("Insufficient balance")

        else:
            accounts[account_number]["balance"] -= amount
            save_accounts(accounts)

            record_transaction(account_number, "Withdrawal", amount)

            print("Please collect your cash")
            print("Remaining balance:",
                  accounts[account_number]["balance"])

    except ValueError:
        print("Enter a valid number")


# Transfer money
def transfer_money(account_number):

    accounts = load_accounts()

    receiver = input("Enter receiver account number: ")

    if receiver not in accounts:
        print("Receiver account not found")
        return

    if receiver == account_number:
        print("Cannot transfer to your own account")
        return

    try:
        amount = float(input("Enter transfer amount: "))

        if amount <= 0:
            print("Enter a valid amount")

        elif amount > accounts[account_number]["balance"]:
            print("Insufficient balance")

        else:
            accounts[account_number]["balance"] -= amount
            accounts[receiver]["balance"] += amount

            save_accounts(accounts)

            record_transaction(
                account_number, "Transfer Sent", amount
            )

            record_transaction(
                receiver, "Transfer Received", amount
            )

            print("Money transferred successfully")

    except ValueError:
        print("Enter a valid amount")


# Change PIN
def change_pin(account_number):

    accounts = load_accounts()

    old_pin = input("Enter old PIN: ")

    if accounts[account_number]["pin"] != hash_pin(old_pin):
        print("Incorrect old PIN")
        return

    new_pin = input("Enter new 4-digit PIN: ")

    if not new_pin.isdigit() or len(new_pin) != 4:
        print("PIN must contain exactly 4 digits")
        return

    accounts[account_number]["pin"] = hash_pin(new_pin)
    save_accounts(accounts)

    print("PIN changed successfully")


# Transaction history
def transaction_history(account_number):

    transactions = load_transactions()

    print("\n===== TRANSACTION HISTORY =====")

    found = False

    for transaction in transactions:

        if transaction["account"] == account_number:
            print(transaction)
            found = True

    if not found:
        print("No transactions found")


# Customer menu
def customer_menu(account_number):

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. Change PIN")
        print("6. Transaction History")
        print("7. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance(account_number)

        elif choice == "2":
            deposit_money(account_number)

        elif choice == "3":
            withdraw_money(account_number)

        elif choice == "4":
            transfer_money(account_number)

        elif choice == "5":
            change_pin(account_number)

        elif choice == "6":
            transaction_history(account_number)

        elif choice == "7":
            print("Logged out successfully")
            break

        else:
            print("Invalid choice")


# Admin login
def admin_login():

    username = input("Enter admin username: ")
    password = input("Enter admin password: ")

    if username == "admin" and password == "admin1234":
        print("Admin login successful")
        return True

    print("Invalid admin credentials")
    return False


# Admin menu
def admin_menu():

    while True:

        print("\n===== ADMIN MENU =====")
        print("1. View All Customers")
        print("2. View All Transactions")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":

            accounts = load_accounts()

            for account, details in accounts.items():

                print(
                    "Account:", account,
                    "| Name:", details["name"],
                    "| Balance:", details["balance"]
                )

        elif choice == "2":

            transactions = load_transactions()

            for transaction in transactions:
                print(transaction)

        elif choice == "3":
            print("Admin logged out")
            break

        else:
            print("Invalid choice")


# Main function
def main():

    initialize_files()

    while True:

        print("\n===== ATM MANAGEMENT SYSTEM =====")
        print("1. Customer Login")
        print("2. Admin Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            account_number = customer_login()

            if account_number:
                customer_menu(account_number)

        elif choice == "2":

            if admin_login():
                admin_menu()

        elif choice == "3":

            print("Thank you for using ATM")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
