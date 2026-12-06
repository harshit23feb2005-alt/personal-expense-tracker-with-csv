"""
Project 03: Personal Expense Tracker with CSV (CLI)
Features:
  1. Add expenses (date, category, description, amount)
  2. View all expenses
  3. Filter expenses (by category, by month, by date range)
  4. Category summary statistics
  5. Data saved permanently in a CSV file (csv module)
"""

import csv
import os
from datetime import datetime

FILENAME = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Health", "Other"]


# ---------- File handling ----------
def init_file():
    """Create the CSV file with a header row if it doesn't exist."""
    if not os.path.exists(FILENAME):
        with open(FILENAME, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Read all expenses from the CSV file and return a list of dicts."""
    expenses = []
    with open(FILENAME, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                row["amount"] = float(row["amount"])
                expenses.append(row)
            except (ValueError, KeyError):
                continue  # skip corrupted rows
    return expenses


def save_expense(expense):
    """Append one expense to the CSV file."""
    with open(FILENAME, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(expense)


# ---------- Input helpers ----------
def get_amount(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Amount must be greater than 0.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def get_date(prompt, allow_blank=False):
    """Ask for a date in YYYY-MM-DD format. Blank = today (if allowed)."""
    while True:
        text = input(prompt).strip()
        if allow_blank and text == "":
            return datetime.now().strftime("%Y-%m-%d")
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("Invalid date. Use format YYYY-MM-DD (e.g. 2026-12-05).")


def choose_category():
    print("Categories:")
    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {cat}")
    while True:
        choice = input("Choose category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Invalid choice.")


# ---------- Display ----------
def print_table(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print(f"\n{'No.':<5}{'Date':<12}{'Category':<15}{'Description':<25}{'Amount':>10}")
    print("-" * 67)
    for i, e in enumerate(expenses, start=1):
        print(f"{i:<5}{e['date']:<12}{e['category']:<15}{e['description'][:24]:<25}{e['amount']:>10.2f}")
    print("-" * 67)
    total = sum(e["amount"] for e in expenses)
    print(f"{'Total':<57}{total:>10.2f}")


# ---------- Features ----------
def add_expense():
    print("\n--- Add Expense ---")
    date = get_date("Date (YYYY-MM-DD, press Enter for today): ", allow_blank=True)
    category = choose_category()
    description = input("Description: ").strip() or "-"
    amount = get_amount("Amount: ")

    save_expense({"date": date, "category": category,
                  "description": description, "amount": amount})
    print("Expense saved!")


def view_expenses():
    print("\n--- All Expenses ---")
    expenses = load_expenses()
    expenses.sort(key=lambda e: e["date"])
    print_table(expenses)


def filter_expenses():
    print("\n--- Filter Expenses ---")
    print("1. By category\n2. By month\n3. By date range")
    choice = input("Choose: ").strip()
    expenses = load_expenses()

    if choice == "1":
        category = choose_category()
        result = [e for e in expenses if e["category"] == category]
    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        result = [e for e in expenses if e["date"].startswith(month)]
    elif choice == "3":
        start = get_date("Start date (YYYY-MM-DD): ")
        end = get_date("End date (YYYY-MM-DD): ")
        result = [e for e in expenses if start <= e["date"] <= end]
    else:
        print("Invalid choice.")
        return

    result.sort(key=lambda e: e["date"])
    print_table(result)


def show_summary():
    print("\n--- Category Summary ---")
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    counts = {}
    for e in expenses:
        cat = e["category"]
        totals[cat] = totals.get(cat, 0) + e["amount"]
        counts[cat] = counts.get(cat, 0) + 1

    grand_total = sum(totals.values())

    print(f"\n{'Category':<15}{'Count':>7}{'Total':>12}{'Share':>9}")
    print("-" * 43)
    for cat, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        share = total / grand_total * 100
        print(f"{cat:<15}{counts[cat]:>7}{total:>12.2f}{share:>8.1f}%")
    print("-" * 43)

    biggest = max(expenses, key=lambda e: e["amount"])
    print(f"\nTotal spent       : {grand_total:.2f}")
    print(f"Number of expenses: {len(expenses)}")
    print(f"Average expense   : {grand_total / len(expenses):.2f}")
    print(f"Highest expense   : {biggest['amount']:.2f} "
          f"({biggest['category']}, {biggest['date']})")
    top_cat = max(totals, key=totals.get)
    print(f"Top category      : {top_cat}")


# ---------- Main menu ----------
def main():
    init_file()
    print("=== Personal Expense Tracker ===")
    while True:
        print("\n1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
