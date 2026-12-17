# Freelancer Budget Tracker

MAC 108 - Intro to Programming with Python, Final Project
LaGuardia Community College, Fall 2026

A command line program for freelancers and remote workers to log income and
expenses, see their net balance, and convert that balance into another
currency using live exchange rates.

## Features

- Log income or expenses with an amount, category, and date
- View all transactions or filter them by category
- Net balance (total income minus total expenses) plus a per-category summary
- Live currency conversion using the free ExchangeRate API (open.er-api.com)
- Transactions are saved to `transactions.json` when you exit and loaded next time
- Input checking so bad entries (letters, negative numbers, wrong dates) don't crash it

## How it's built

| Concept | Where it's used |
|---|---|
| Classes / `__init__` | `Transaction` stores one record, `BudgetManager` holds the list and does totals |
| List of objects | `BudgetManager.transactions` |
| Dictionaries | `to_dict()`, `get_category_totals()`, parsing the API's JSON |
| Tuples | `CATEGORIES` and `TRANSACTION_TYPES` can't be changed while running |
| Sets | `get_unique_categories()` and `get_active_dates()` remove duplicates for the summary |
| while True menu | `main()`, exits with `break` |
| try/except | number input, API connection, JSON file loading |
| requests + JSON | `get_exchange_rates()` |

## How to run

1. Install Python 3
2. Install the requests library:
   ```
   pip install -r requirements.txt
   ```
3. Run the program:
   ```
   python budget_tracker.py
   ```

Option 5 needs an internet connection. If you're offline it shows a message
instead of crashing.
