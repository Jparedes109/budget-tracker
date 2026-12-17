# MAC 108 Final Project - Freelancer Budget Tracker
# Author: Jorge Paredes
#
# A command line program that keeps track of income and expenses,
# shows the net balance, and converts the balance into another
# currency using live exchange rates from a free public API.

import json
from datetime import date

import requests

# Tuples are immutable, so nobody can add or change a category
# while the program is running.
CATEGORIES = ("Food", "Rent", "Freelance", "Utilities", "Entertainment")
TRANSACTION_TYPES = ("income", "expense")

API_URL = "https://open.er-api.com/v6/latest/"
SAVE_FILE = "transactions.json"


class Transaction:
    """One income or expense record."""

    def __init__(self, amount, category, trans_type, trans_date):
        self.amount = amount
        self.category = category
        self.trans_type = trans_type
        self.trans_date = trans_date

    def to_dict(self):
        # used when saving the records to the json file
        return {
            "amount": self.amount,
            "category": self.category,
            "type": self.trans_type,
            "date": self.trans_date,
        }

    def __str__(self):
        return (f"{self.trans_date} | {self.trans_type.capitalize():<7} | "
                f"{self.category:<13} | ${self.amount:,.2f}")


class BudgetManager:
    """Holds the list of Transaction objects and does the math on them."""

    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def get_total(self, trans_type):
        # trans_type is either "income" or "expense"
        total = 0
        for t in self.transactions:
            if t.trans_type == trans_type:
                total += t.amount
        return total

    def get_net_balance(self):
        return self.get_total("income") - self.get_total("expense")

    def filter_by_category(self, category):
        results = []
        for t in self.transactions:
            if t.category == category:
                results.append(t)
        return results

    def get_unique_categories(self):
        # a set will automatically ignore duplicates
        used = set()
        for t in self.transactions:
            used.add(t.category)
        return used

    def get_active_dates(self):
        dates = set()
        for t in self.transactions:
            dates.add(t.trans_date)
        return dates

    def get_category_totals(self):
        # adds up how much money went through each category
        totals = {}
        for t in self.transactions:
            totals[t.category] = totals.get(t.category, 0) + t.amount
        return totals

    def save_to_file(self, filename=SAVE_FILE):
        # turns every object into a dictionary so json can save it
        records = []
        for t in self.transactions:
            records.append(t.to_dict())
        with open(filename, "w") as file:
            json.dump(records, file, indent=4)

    def load_from_file(self, filename=SAVE_FILE):
        try:
            with open(filename, "r") as file:
                records = json.load(file)
        except FileNotFoundError:
            return 0  # first time running, nothing saved yet
        except json.JSONDecodeError:
            print("Warning: save file is damaged, starting with no records.")
            return 0

        for record in records:
            t = Transaction(record["amount"], record["category"],
                            record["type"], record["date"])
            self.add_transaction(t)
        return len(records)


# ---------- helper functions for the menu ----------

def get_amount():
    """Keeps asking until the user types a positive number."""
    while True:
        text = input("Amount: $").strip()
        try:
            amount = float(text)
        except ValueError:
            print("That's not a number. Try something like 25 or 49.99")
            continue
        if amount <= 0:
            print("Amount has to be more than 0.")
        else:
            return round(amount, 2)


def get_choice_from(options, label):
    """Shows a numbered list from a tuple and returns the picked item."""
    for i in range(len(options)):
        print(f"  {i + 1}. {options[i]}")
    while True:
        pick = input(f"Choose a {label} (1-{len(options)}): ").strip()
        if pick.isdigit() and 1 <= int(pick) <= len(options):
            return options[int(pick) - 1]
        print("Invalid choice, pick one of the numbers shown.")


def get_date():
    """Enter = today. Otherwise the date has to look like YYYY-MM-DD."""
    while True:
        text = input("Date (YYYY-MM-DD, or press Enter for today): ").strip()
        if text == "":
            return str(date.today())
        parts = text.split("-")
        if (len(parts) == 3 and len(parts[0]) == 4 and parts[0].isdigit()
                and parts[1].isdigit() and parts[2].isdigit()
                and 1 <= int(parts[1]) <= 12 and 1 <= int(parts[2]) <= 31):
            return text
        print("Wrong format. Example: 2026-12-14")


def log_transaction(manager):
    print("\n--- Log a New Transaction ---")
    trans_type = get_choice_from(TRANSACTION_TYPES, "type")
    category = get_choice_from(CATEGORIES, "category")
    amount = get_amount()
    trans_date = get_date()

    new_t = Transaction(amount, category, trans_type, trans_date)
    manager.add_transaction(new_t)
    print(f"Saved: {new_t}")


def view_transactions(transactions, title):
    print(f"\n--- {title} ---")
    if len(transactions) == 0:
        print("No transactions to show yet.")
        return
    print("Date       | Type    | Category      | Amount")
    print("-" * 48)
    for t in transactions:
        print(t)
    print(f"Total records: {len(transactions)}")


def filter_menu(manager):
    if len(manager.transactions) == 0:
        print("\nNothing to filter yet. Log a transaction first.")
        return
    print("\n--- Filter by Category ---")
    category = get_choice_from(CATEGORIES, "category")
    results = manager.filter_by_category(category)
    view_transactions(results, f"{category} Transactions")


def show_balance(manager):
    income = manager.get_total("income")
    expenses = manager.get_total("expense")
    print("\n--- Current Balance ---")
    print(f"Total income:   ${income:,.2f}")
    print(f"Total expenses: ${expenses:,.2f}")
    print(f"Net balance:    ${manager.get_net_balance():,.2f}")

    if len(manager.transactions) == 0:
        return

    # sorted() turns the set into an alphabetical list
    totals = manager.get_category_totals()
    print("\nBy category:")
    for category in sorted(manager.get_unique_categories()):
        print(f"  {category:<13} ${totals[category]:,.2f}")
    print(f"Days with activity: {len(manager.get_active_dates())}")


def get_exchange_rates(base="USD"):
    """Calls the API and returns the rates dictionary, or None if it fails."""
    try:
        response = requests.get(API_URL + base, timeout=10)
    except requests.exceptions.RequestException:
        print("Could not connect to the exchange rate service. "
              "Check your internet and try again.")
        return None

    if response.status_code != 200:
        print(f"The API returned an error (status {response.status_code}).")
        return None

    try:
        data = response.json()  # JSON text -> python dictionary
    except ValueError:
        print("The API sent back data that isn't valid JSON.")
        return None

    if data.get("result") != "success":
        print("The API could not give us rates right now.")
        return None

    print(f"Rates last updated: {data.get('time_last_update_utc', 'unknown')}")
    return data["rates"]


def convert_balance(manager):
    print("\n--- Currency Converter ---")
    balance = manager.get_net_balance()
    print(f"Your net balance is ${balance:,.2f} USD")

    rates = get_exchange_rates()
    if rates is None:
        return

    code = input("Convert to which currency? (ex: EUR, MXN, GBP, JPY): ")
    code = code.strip().upper()
    if code == "":
        print("No currency entered.")
    elif code not in rates:
        print(f"'{code}' is not a currency code the API knows.")
    else:
        rate = rates[code]
        converted = balance * rate
        print(f"1 USD = {rate} {code}")
        print(f"${balance:,.2f} USD = {converted:,.2f} {code}")


def show_menu():
    print("\n========= Freelancer Budget Tracker =========")
    print("1. Log a new transaction")
    print("2. View all transactions")
    print("3. Filter transactions by category")
    print("4. Show net balance")
    print("5. Convert balance to another currency")
    print("6. Exit")


def main():
    manager = BudgetManager()
    loaded = manager.load_from_file()
    if loaded > 0:
        print(f"Loaded {loaded} saved transactions.")

    while True:
        show_menu()
        choice = input("Pick an option (1-6): ").strip()

        if choice == "1":
            log_transaction(manager)
        elif choice == "2":
            view_transactions(manager.transactions, "All Transactions")
        elif choice == "3":
            filter_menu(manager)
        elif choice == "4":
            show_balance(manager)
        elif choice == "5":
            convert_balance(manager)
        elif choice == "6":
            manager.save_to_file()
            print("Transactions saved. Goodbye!")
            break
        else:
            print("Invalid option. Please type a number from 1 to 6.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Ctrl+C closes the program without a scary error message
        print("\nProgram closed.")
