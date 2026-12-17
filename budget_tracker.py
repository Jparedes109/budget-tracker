# MAC 108 Final Project - Freelancer Budget Tracker
# Author: Jorge Paredes
#
# Transaction stores one record. BudgetManager holds all of them
# in a list and does the totals.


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


# testing the manager with some fake data
manager = BudgetManager()
manager.add_transaction(Transaction(2500, "Freelance", "income", "2026-12-01"))
manager.add_transaction(Transaction(1200, "Rent", "expense", "2026-12-01"))
manager.add_transaction(Transaction(42.5, "Food", "expense", "2026-12-02"))

for t in manager.transactions:
    print(t)

print("Income:", manager.get_total("income"))
print("Expenses:", manager.get_total("expense"))
print("Net balance:", manager.get_net_balance())
