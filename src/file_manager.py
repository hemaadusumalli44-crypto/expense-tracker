import json, os

FILE = "data/expenses.json"

def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f)

def load_expenses():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)
