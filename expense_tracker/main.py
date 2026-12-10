
from datetime import datetime
from file_handler import save_expense, load_expenses


def add_expense():
    print("\n===== Add New Expense =====")

    date = input("Enter Date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    category = input("Enter Category: ").strip()
    description = input("Enter Description: ").strip()

    if not category or not description:
        print("Category and Description cannot be empty!")
        return

    try:
        amount = float(input("Enter Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Invalid amount! Enter a numeric value.")
        return

    save_expense(date, category, description, amount)


def view_expenses():
    print("\n===== All Expenses =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        print(
            f"Date: {expense['Date']} | "
            f"Category: {expense['Category']} | "
            f"Description: {expense['Description']} | "
            f"Amount: {expense['Amount']}"
        )
def calculate_total_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    total = sum(float(expense["Amount"]) for expense in expenses)

    print("\n===== Total Expenses =====")
    print(f"Total Amount: Rs. {total:.2f}")
def generate_summary_report():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["Category"]
        amount = float(expense["Amount"])

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    total = sum(category_totals.values())
    total_expenses = len(expenses)

    highest_expense = max(
    expenses,
    key=lambda expense: float(expense["Amount"])
)
    total_expenses = len(expenses)

    highest_expense = max(
    expenses,
    key=lambda expense: float(expense["Amount"])
)
    
    print("\n===== Expense Summary Report =====")

    print(f"Total Number of Expenses: {total_expenses}")
    print(f"Total Expenses: Rs. {total:.2f}")
    print(f"Total Entries: {total_expenses}")

    print(
    f"Highest Expense: {highest_expense['Category']} - "
    f"Rs. {float(highest_expense['Amount']):.2f}"
)

    print(
    f"Highest Expense: {highest_expense['Category']} - "
    f"{highest_expense['Description']} "
    f"(Rs. {float(highest_expense['Amount']):.2f})"
)

    print("\nCategory-wise Expenses:")

    for category, amount in category_totals.items():
        print(f"{category}: Rs. {amount:.2f}")  
    total_expenses = len(expenses)

    highest_expense = max(
    expenses,
    key=lambda expense: float(expense["Amount"])
)  
    def generate_monthly_summary():
     expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    monthly_totals = {}

    for expense in expenses:
        month = expense["Date"][:7]
        amount = float(expense["Amount"])

        monthly_totals[month] = (
            monthly_totals.get(month, 0) + amount
        )

    print("\n===== Monthly Expense Summary =====")

    for month, total in sorted(monthly_totals.items()):
        print(f"{month}: Rs. {total:.2f}")
        
def generate_monthly_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    monthly_totals = {}

    for expense in expenses:
        month = expense["Date"][:7]
        amount = float(expense["Amount"])

        monthly_totals[month] = (
            monthly_totals.get(month, 0) + amount
        )

    print("\n===== Monthly Expense Summary =====")

    for month, total in sorted(monthly_totals.items()):
        print(f"{month}: Rs. {total:.2f}")    
def search_by_category():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    search_category = input("Enter category to search: ").strip().lower()

    found = False

    print("\n===== Category Search Results =====")

    for expense in expenses:
        if expense["Category"].strip().lower() == search_category:
            print(
                f"Date: {expense['Date']} | "
                f"Category: {expense['Category']} | "
                f"Description: {expense['Description']} | "
                f"Amount: Rs. {float(expense['Amount']):.2f}"
            )
            found = True

    if not found:
        print("No expenses found for this category.")
        
def sort_expenses_by_amount():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    sorted_expenses = sorted(
        expenses,
        key=lambda expense: float(expense["Amount"]),
        reverse=True
    )

    print("\n===== Expenses Sorted by Amount =====")

    for expense in sorted_expenses:
        print(
            f"Date: {expense['Date']} | "
            f"Category: {expense['Category']} | "
            f"Description: {expense['Description']} | "
            f"Amount: Rs. {float(expense['Amount']):.2f}"
        )
        
def export_summary_to_file():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found to export.")
        return

    total = sum(float(expense["Amount"]) for expense in expenses)

    highest_expense = max(
        expenses,
        key=lambda expense: float(expense["Amount"])
    )

    category_totals = {}

    for expense in expenses:
        category = expense["Category"]
        amount = float(expense["Amount"])

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    try:
        with open("expense_summary.txt", "w", encoding="utf-8") as file:
            file.write("===== EXPENSE SUMMARY =====\n\n")
            file.write(f"Total Entries: {len(expenses)}\n")
            file.write(f"Total Spent: Rs. {total:.2f}\n")

            file.write(
                f"Highest Expense: {highest_expense['Category']} - "
                f"Rs. {float(highest_expense['Amount']):.2f}\n"
            )

            file.write("\nCategory-wise Expenses:\n")

            for category, amount in category_totals.items():
                file.write(f"{category}: Rs. {amount:.2f}\n")

        print("Summary exported successfully!")
        print("File created: expense_summary.txt")

    except OSError as error:
        print(f"Error exporting summary: {error}")



def main():
    while True:
        print("\n================================")
        print("       EXPENSE TRACKER")
        print("================================")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenses")
        print("4. Generate Summary Report")
        print("5. Exit")
        print("6. Monthly Expense Summary")
        print("7. Search Expenses by Category")
        print("8. Sort Expenses by Amount")
        print("9. Export Summary to File")
        print("================================")

        choice = input("Enter your choice (1-9): ").strip()
        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_total_expenses()

        elif choice == "4":
            generate_summary_report()

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            print("Program closed successfully.")
            break
        elif choice == "6":
            generate_monthly_summary()
        elif choice == "7":
            search_by_category()
        elif choice == "8":
            sort_expenses_by_amount()
        elif choice == "9":
            export_summary_to_file()
        else:
            print("Invalid choice! Please select 1 to 9.")


if __name__ == "__main__":
    main()
