
import csv
import os

FILE_NAME = os.path.join(os.path.dirname(__file__), "expenses.csv")

def save_expense(date, category, description, amount):
    file_exists = os.path.isfile(FILE_NAME)

    try:
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists or os.path.getsize(FILE_NAME) == 0:
                writer.writerow(["Date", "Category", "Description", "Amount"])

            writer.writerow([date, category, description, amount])

        print("Expense saved successfully!")

    except OSError as error:
        print(f"Error saving expense: {error}")


def load_expenses():
    expenses = []

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expenses.append(row)

    except FileNotFoundError:
        print("No previous expense records found.")

    except OSError as error:
        print(f"Error loading expenses: {error}")

    return expenses
