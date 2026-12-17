# MAC 108 Final Project - Freelancer Budget Tracker
# Author: Jorge Paredes
#
# Added fixed categories (tuple), filtering, and sets so the
# summary never lists the same category or date twice.

# Tuples are immutable, so nobody can add or change a category
# while the program is running.
CATEGORIES = ("Food", "Rent", "Freelance", "Utilities", "Entertainment")
TRANSACTION_TYPES = ("income", "expense")


class Transaction:
    """One income or expense record."""

    def __init__(self, amount, category, trans_type, trans_date):
        self.amount = amount
        self.category = category
        self.trans_type = trans_type
        self.trans_date = trans_date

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


# testing the new methods
manager = BudgetManager()
manager.add_transaction(Transaction(2500, "Freelance", "income", "2026-12-01"))
manager.add_transaction(Transaction(1200, "Rent", "expense", "2026-12-01"))
manager.add_transaction(Transaction(42.5, "Food", "expense", "2026-12-02"))
manager.add_transaction(Transaction(18, "Food", "expense", "2026-12-02"))

print("Food only:")
for t in manager.filter_by_category("Food"):
    print(t)

print("Categories used:", sorted(manager.get_unique_categories()))
print("Days with activity:", len(manager.get_active_dates()))
print("Totals:", manager.get_category_totals())

# this should fail because tuples can't be changed
try:
    CATEGORIES[0] = "Travel"
except TypeError:
    print("Can't change CATEGORIES, it's a tuple")
