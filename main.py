from datetime import date
from src.expense import create_expense
from src.menu import show_menu
from src.reports import category_report, analysis
from src.file_manager import save_expenses, load_expenses
from src.utils import get_total
expenses = load_expenses()

while True:
    show_menu()
    choice = input("Choose (1-6): ")

    if choice == "1":
        amount = float(input("Amount: "))
        category = input("Category (Food/Travel/Shopping/Other): ")
        expenses.append(create_expense(amount, category, str(date.today())))
        save_expenses(expenses)
        print("Saved!")

    elif choice == "2":
        print("\nYour Expenses:")
        for e in expenses:
            print(f"{e['date']} | {e['category']} - Rs.{e['amount']}")

    elif choice == "3":
        print(f"Total Spent: Rs.{get_total(expenses)}")

    elif choice == "4":
        print("\n--- CATEGORY REPORT ---")
        report = category_report(expenses)
        for cat, total in report.items():
            print(f"{cat}: Rs.{total}")

    elif choice == "5":
        print("\n--- ANALYSIS ---")
        result = analysis(expenses)
        if result:
            print(f"Count: {result['count']}")
            print(f"Total: Rs.{result['total']}")
            print(f"Average: Rs.{result['average']:.2f}")
            print(f"Highest: {result['highest']['category']} - Rs.{result['highest']['amount']}")

    elif choice == "6":
        print("Bye!")
        break
