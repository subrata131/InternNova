import csv
import datetime
from abc import ABC, abstractmethod

FILE_NAME = "expenses.csv"
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Other"]
MONTHLY_BUDGET = 5000

MENU = """
1. Add expense
2. Add monthly (recurring) expense
3. View all expenses
4. Delete an expense
5. Spending by category
6. Monthly report
7. Highest expense
8. Exit"""


class Record(ABC):
    """Abstract base class: every record must be able to describe itself."""

    def __init__(self, title, amount, date):
        self._title = title
        self._date = date
        self.__amount = 0              # private, changed only by set_amount()
        self.set_amount(amount)

    def get_amount(self):
        return self.__amount

    def set_amount(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        self.__amount = amount

    def get_title(self):
        return self._title

    def get_date(self):
        return self._date

    @abstractmethod
    def describe(self):
        pass


class Expense(Record):
    recurring = False

    def __init__(self, title, amount, category, date):
        super().__init__(title, amount, date)
        self.category = category

    def describe(self):
        return f"{self._date} | {self._title:<16} | {self.category:<8} | Rs.{self.get_amount():>8.2f}"

    def to_row(self):
        return [self._title, self.get_amount(), self.category, self._date,
                "yes" if self.recurring else "no"]


class RecurringExpense(Expense):
    recurring = True

    def describe(self):                # polymorphism: same method, different output
        return super().describe() + "  (monthly)"


class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.load()

    def load(self):
        try:
            with open(FILE_NAME, "r", newline="") as file:
                for row in csv.reader(file):
                    try:
                        title, amount, category, date, monthly = row
                        kind = RecurringExpense if monthly == "yes" else Expense
                        self.expenses.append(kind(title, float(amount), category, date))
                    except ValueError:
                        print("Skipped a damaged line in", FILE_NAME, ":", row)
        except FileNotFoundError:
            pass                       # first run: no file yet

    def save(self):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            for item in self.expenses:
                writer.writerow(item.to_row())

    def add(self, expense):
        self.expenses.append(expense)
        self.save()

    def delete(self, number):
        if number < 1:
            raise IndexError("Record number out of range")
        removed = self.expenses.pop(number - 1)
        self.save()
        return removed

    def total(self, items=None):
        items = self.expenses if items is None else items
        return sum(item.get_amount() for item in items)

    def by_category(self):
        totals = {}
        for item in self.expenses:
            totals[item.category] = totals.get(item.category, 0) + item.get_amount()
        return totals

    def in_month(self, month):
        return [item for item in self.expenses if item.get_date().startswith(month)]

    def highest(self):
        return max(self.expenses, key=lambda item: item.get_amount())


def ask_title():
    while True:
        title = input("Title: ").strip()
        if title:
            return title
        print("Title cannot be empty.")


def ask_amount():
    while True:
        try:
            value = float(input("Amount (Rs.): "))
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a positive number.")


def ask_category():
    for number, name in enumerate(CATEGORIES, start=1):
        print(f"  {number}. {name}")
    while True:
        try:
            choice = int(input("Choose category number: "))
            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]
        except ValueError:
            pass
        print("Please choose a number from the list.")


def ask_date():
    while True:
        text = input("Date YYYY-MM-DD (Enter for today): ").strip()
        if text == "":
            return datetime.date.today().isoformat()
        try:
            datetime.datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")


def ask_month():
    default = datetime.date.today().strftime("%Y-%m")
    while True:
        text = input(f"Month YYYY-MM (Enter for {default}): ").strip()
        if text == "":
            return default
        try:
            datetime.datetime.strptime(text, "%Y-%m")
            return text
        except ValueError:
            print("Invalid month. Use YYYY-MM.")


def add_expense(tracker, recurring):
    title = ask_title()
    amount = ask_amount()
    category = ask_category()
    date = ask_date()
    kind = RecurringExpense if recurring else Expense
    tracker.add(kind(title, amount, category, date))
    print("Expense added.")


def show_all(tracker):
    if not tracker.expenses:
        print("No expenses recorded yet.")
        return
    print("\nNo | Date       | Title            | Category | Amount")
    print("-" * 62)
    for number, item in enumerate(tracker.expenses, start=1):
        print(f"{number:<2} | {item.describe()}")
    print("-" * 62)
    print(f"Total: Rs.{tracker.total():.2f}")


def show_summary(tracker):
    if not tracker.expenses:
        print("No expenses recorded yet.")
        return
    grand = tracker.total()
    print("\n--- Spending by category ---")
    ranked = sorted(tracker.by_category().items(), key=lambda pair: pair[1], reverse=True)
    for category, amount in ranked:
        percent = amount / grand * 100
        print(f"{category:<9} Rs.{amount:>8.2f}  {percent:>5.1f}%  {'#' * int(percent // 5)}")
    print(f"{'Total':<9} Rs.{grand:>8.2f}")


def show_month(tracker):
    month = ask_month()
    items = tracker.in_month(month)
    if not items:
        print("No expenses found for", month)
        return
    total = tracker.total(items)
    print(f"\n--- Report for {month} ---")
    for item in items:
        print(item.describe())
    print(f"Total spent : Rs.{total:.2f}")
    print(f"Budget      : Rs.{MONTHLY_BUDGET:.2f}")
    if total > MONTHLY_BUDGET:
        print(f"Over budget by Rs.{total - MONTHLY_BUDGET:.2f}")
    else:
        print(f"Remaining   : Rs.{MONTHLY_BUDGET - total:.2f}")


def main():
    print("=== Expense Tracker ===")
    print("Today:", datetime.date.today().strftime("%d %B %Y"))
    tracker = ExpenseTracker()
    while True:
        print(MENU)
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Please enter a number from 1 to 8.")
            continue
        if choice == 1:
            add_expense(tracker, False)
        elif choice == 2:
            add_expense(tracker, True)
        elif choice == 3:
            show_all(tracker)
        elif choice == 4:
            show_all(tracker)
            if tracker.expenses:
                try:
                    removed = tracker.delete(int(input("Enter record number to delete: ")))
                    print("Deleted:", removed.get_title())
                except (ValueError, IndexError):
                    print("Invalid record number.")
        elif choice == 5:
            show_summary(tracker)
        elif choice == 6:
            show_month(tracker)
        elif choice == 7:
            if tracker.expenses:
                print("Highest expense:")
                print(tracker.highest().describe())
            else:
                print("No expenses recorded yet.")
        elif choice == 8:
            print("Data saved. Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 8.")


if __name__ == "__main__":
    main()