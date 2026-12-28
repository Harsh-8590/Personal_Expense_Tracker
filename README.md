# Expense Tracker (CLI)

A simple command-line expense tracker written in Python. It saves your expenses in a CSV file, so your data is still there the next time you run it. No external libraries needed.

## Features

- **Add expense**: date, category, amount and note, with input validation
- **View all expenses**: shows every saved expense in a table
- **Monthly summary**: category-wise totals and the grand total for any month
- **Delete expense**: remove a wrongly entered expense by its number
- **Persistent storage**: everything is saved in `Expense.csv`
- **Error handling**: invalid dates, negative amounts, empty categories and a missing file are all handled without crashing

## Tech used

- Python 3.10+ (uses `match/case`)
- Standard library only: `csv`, `os`, `datetime`, `collections`

## How to run

```bash
git clone https://github.com/Harsh-8590/Personal_Expense_Tracker.git
cd Personal_Expense_Tracker
python main.py
```

## Example

Adding three expenses, then viewing all expenses and the December 2026 summary:

```
========= Expense tracker =========

1. Add expense
2. View All
3. Monthly summary
4. Delete expense
5. Exit

Enter Choice: 1
Enter date (YYYY-MM-DD): 2026-12-26
Enter category: Food
Enter amount: 250
Enter note: Lunch with friends
Added Successfully!

(Two more expenses added the same way:
 2026-12-27 | Transport | 120 | Cab to office
 2026-12-28 | Food      | 180 | Dinner)

Enter Choice: 2

========== ALL EXPENSES ==========
Date        Category           Amount  Note
2026-12-26  Food               250.0  Lunch with friends
2026-12-27  Transport          120.0  Cab to office
2026-12-28  Food               180.0  Dinner

Enter Choice: 3
Enter month (YYYY-MM): 2026-12

========== SUMMARY: 2026-12 ==========
Food            : ₹430.00
Transport       : ₹120.00
-------------------------------------
Total Expense    : ₹550.00

Enter Choice: 4

========== DELETE EXPENSE ==========
1. 2026-12-26  Food             250.0  Lunch with friends
2. 2026-12-27  Transport        120.0  Cab to office
3. 2026-12-28  Food             180.0  Dinner

Enter expense number to delete: 2
Deleted Successfully: Transport - ₹120.0
```

## How it works

1. **Add** validates the date with `datetime.strptime`, checks that the category is not empty and the amount is a positive number, then appends a row to `Expense.csv` (the header is written only once).
2. **View All** reads the file with `csv.DictReader` and prints each row as a table.
3. **Monthly summary** keeps rows whose date starts with the chosen month (`YYYY-MM`) and adds up amounts per category using `defaultdict(float)`.
4. **Delete** loads all rows into a list, removes the chosen one, and rewrites the file (a CSV row can't be removed in place).

## Data format

`Expense.csv`:

```
date,category,amount,note
2026-12-26,Food,250.0,Lunch with friends
```

## Concepts practiced

File handling, CSV module, exception handling, `datetime` validation, dictionaries (`defaultdict`), list operations, functions, `match/case`.

## Known limitations / future improvements

- Delete has no confirmation prompt
- No option to edit an existing expense
- Monthly summary does not show the highest-spending category
- File-reading code is repeated in several functions (could be moved into one helper)
- Could add a web or GUI version, charts, or SQLite storage

## Author

Harsh, [GitHub](https://github.com/Harsh-8590)
