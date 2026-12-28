# Expense tracker
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE = "Expense.csv"
FIELDS = ["date", "category", "amount", "note"]


def Menu():
    while True:
        print("""
        ========= Expense tracker =========

        1. Add expense
        2. View All
        3. Monthly summary
        4. Delete expense
        5. Exit

        ====================================
        """)

        try:
            Choice = int(input("Enter Choice: "))
        except ValueError:
            print("Invalid Input!")
            continue

        match Choice:
            case 1:
                Add()
            case 2:
                View_All()
            case 3:
                Monthly_Summary()
            case 4:
                Delete()
            case 5:
                print("Visit Again!")
                break
            case _:
                print("Invalid Input")


def Add():

    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip().title()
        if not category.strip():
            print("Category cannot be empty!")
            return

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        note = input("Enter note: ")

    except ValueError:
        print("Invalid Input!")
        return

    file_exists = os.path.exists(FILE)

    with open(FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)

        if not file_exists or os.path.getsize(FILE) == 0:
            writer.writeheader()

        writer.writerow({
            "date": date,
            "category": category,
            "amount": amount,
            "note": note
        })

    print("Added Successfully!")


def View_All():
    try:
        with open(FILE, "r", newline="") as f:
            expenses = list(csv.DictReader(f))
    except FileNotFoundError:
        print("No expenses recorded yet.")
        return

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n========== ALL EXPENSES ==========")
    print(f"{'Date':<12}{'Category':<15}{'Amount':>10}  Note")
    for row in expenses:
        print(f"{row['date']:<12}{row['category']:<15}{row['amount']:>10}  {row['note']}")

def Monthly_Summary():

    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid Month!")
        return

    summary = defaultdict(float)
    total = 0.0

    try:
        with open(FILE, "r", newline="") as f:
            reader = csv.DictReader(f)

            for row in reader:

                if row["date"].startswith(month):

                    category = row["category"]
                    amount = float(row["amount"])

                    summary[category] += amount
                    total += amount

    except FileNotFoundError:
        print("No expenses recorded yet.")
        return

    if not summary:
        print("No expenses found for this month.")
        return

    print(f"\n========== SUMMARY: {month} ==========")

    for category, amount in summary.items():
        print(f"{category:<15} : ₹{amount:.2f}")

    print("-------------------------------------")
    print(f"Total Expense    : ₹{total:.2f}")


def Delete():

    try:
        with open(FILE, "r", newline="") as f:
            reader = csv.DictReader(f)
            expenses = list(reader)

    except FileNotFoundError:
        print("No expenses recorded yet.")
        return

    if not expenses:
        print("No expenses to delete.")
        return

    print("\n========== DELETE EXPENSE ==========")

    for i, row in enumerate(expenses, start=1):
        print(
            f"{i}. {row['date']}  "
            f"{row['category']:<12} "
            f"{row['amount']:>8}  "
            f"{row['note']}"
        )

    try:
        choice = int(input("\nEnter expense number to delete: "))

        if choice < 1 or choice > len(expenses):
            print("Invalid expense number!")
            return

    except ValueError:
        print("Invalid Input!")
        return

    deleted = expenses.pop(choice - 1)

    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)

    print(f"Deleted Successfully: {deleted['category']} - ₹{deleted['amount']}")


if __name__ == "__main__":
    Menu()
