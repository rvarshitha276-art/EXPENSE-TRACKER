import csv
from datetime import datetime

# File to store expenses
FILENAME = "expenses.csv"

# Function to add an expense
def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    description = input("Enter description: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return
    
    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])
    print("✅ Expense added successfully!")

# Function to view all expenses
def view_expenses():
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            print("\nDate        | Category   | Description      | Amount")
            print("-" * 50)
            for row in reader:
                print(f"{row[0]} | {row[1]:10} | {row[2]:15} | ₹{row[3]}")
    except FileNotFoundError:
        print("No expenses recorded yet.")

# Function to view summary by category
def summary_by_category():
    try:
        category_totals = {}
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                category_totals[row[1]] = category_totals.get(row[1], 0) + float(row[3])
        
        print("\n📊 Expense Summary by Category:")
        for category, total in category_totals.items():
            print(f"{category}: ₹{total:.2f}")
    except FileNotFoundError:
        print("No expenses recorded yet.")

# Main menu
def main():
    print("📒 Expense Tracker")
    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary by Category")
        print("4. Exit")
        
        choice = input("Choose an option: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summary_by_category()
        elif choice == "4":
            print("Goodbye! 💰")
            break
        else:
            print("Invalid choice! Please try again.")

# Run the program
main()
