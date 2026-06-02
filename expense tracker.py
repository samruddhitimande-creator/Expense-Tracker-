import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def initialize_file():
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])
    except FileExistsError:
        pass


def add_expense():
    date = input("Enter Date (DD-MM-YYYY) or press Enter for today: ")

    if not date:
        date = datetime.now().strftime("%d-%m-%Y")

    category = input("Enter Category (Food, Travel, Shopping, etc.): ")

    try:
        amount = float(input("Enter Amount: "))
    except ValueError:
        print("Invalid amount!")
        return

    description = input("Enter Description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added successfully!")


def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No expenses found.")


def generate_report():
    total = 0
    category_totals = {}

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                amount = float(row["Amount"])
                category = row["Category"]

                total += amount

                if category in category_totals:
                    category_totals[category] += amount
                else:
                    category_totals[category] = amount

        print("\n----- Expense Report -----")
        print(f"Total Expenses: ₹{total:.2f}")

        print("\nCategory-wise Expenses:")
        for category, amount in category_totals.items():
            print(f"{category}: ₹{amount:.2f}")

    except FileNotFoundError:
        print("No expense data found.")


def filter_by_date():
    search_date = input("Enter date (DD-MM-YYYY): ")

    found = False

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            print("\nExpenses on", search_date)
            for row in reader:
                if row["Date"] == search_date:
                    print(
                        f"{row['Date']} | {row['Category']} | ₹{row['Amount']} | {row['Description']}"
                    )
                    found = True

        if not found:
            print("No expenses found for this date.")

    except FileNotFoundError:
        print("No expense data found.")


def main():
    initialize_file()

    while True:
        print("\n===== DAILY EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Generate Report")
        print("4. Filter Expenses by Date")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            generate_report()

        elif choice == "4":
            filter_by_date()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()