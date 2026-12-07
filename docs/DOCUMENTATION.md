# Expense Tracker - Complete Documentation

## 1. Project Overview and Objectives
Expense Tracker is a Python application to manage daily expenses.
Objectives:
- Add new expenses easily (Add)
- View all saved expenses (Reporting)
- Category-wise total and analysis (Analysis)
- Save data permanently in CSV file

This project focuses only on Add, Reporting and Analysis.

## 2. Setup and Installation Instructions
Step 1: Install Python 3.10+
Step 2: Clone repo:
git clone https://github.com/hemaadusumalli44-crypto/expense-tracker
Step 3: Install libraries:
pip install pandas
Step 4: Run:
python src/main.py

## 3. Code Structure Explanation
expense-tracker/
├── src/main.py - Entry point, starts app
├── src/menu.py - Shows menu, takes user input
├── src/expense.py - Expense class, data model
├── src/file_manager.py - Save / Load CSV file
├── src/reports.py - Reporting and Analysis (Category total, Overall total)
├── data/ - expenses.csv stored here
├── docs/ - Documentation
├── tests/ - Unit tests
├── screenshots/ - App screenshots
└── README.md

## 4. Screenshots of Working Application
- screenshots/Screenshot 1.png - Add Expense - Expense Added Successfully
- screenshots/Screenshot 2.png - View All Expenses - Reporting view showing all saved expenses
Both screenshots prove Add and Reporting are working.

## 5. How Technical Requirements Were Met
- Language: Python used for full project
- Data Storage: CSV + Pandas DataFrame used
- Modular Code: 5 separate files for clean structure
- Add Feature: User enters Category, Amount, Description -> Saved in CSV
- Reporting Feature: View All shows all expenses from CSV
- Analysis Feature: reports.py uses groupby('category') to calculate category-wise total and overall total
- Validation: Amount must be number and > 0, else error shown
- Testing: tests/test_expense.py with 3 test cases - all PASS
- Documentation: README + docs/ + screenshots provided

## What Was NOT Done
- Chart / Pie Chart - Not implemented in this version
- Budget Check - Not implemented in this version
Future scope lo chart add cheyavachu.

## Troubleshooting
- pandas not found -> pip install pandas
- expenses.csv not found -> First run lo auto create avuthundi
