# MAC 108 Final Project - Freelancer Budget Tracker
# Author: Jorge Paredes
#
# Starting with the Transaction class. Each transaction is one
# income or expense record.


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


# quick test to make sure the class works
t1 = Transaction(2500, "Freelance", "income", "2026-12-01")
t2 = Transaction(42.5, "Food", "expense", "2026-12-02")
print(t1)
print(t2)
print(t1.amount + 100)
