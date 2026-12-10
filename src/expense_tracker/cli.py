
"""
Expense Tracker - Beginner Python Project
"""

import math

# STEP 1 - Take and validate the monthly budget
while True:
    try:
        budget = float(input("Enter your Monthly Budget : "))
        if not math.isfinite(budget):
            print("Please enter a valid finite number.")
        elif budget <= 0:
            print("Monthly budget must be greater than zero.")
        else:
            break
    except ValueError:
        print("Please enter a valid number for your budget.")

# Step 2: Create an empty list to store expenses
expenses = []

# Step 3: Main application menu
while True:

    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Check Remaining Budget")
    print("5. Exit")

    choice = input("\nEnter your choice : ")


    if choice == "1":

        while True:
            expense_name = input("Enter expense name : ").strip()
            if expense_name:
                break
            print("Expense name cannot be empty.")

        while True:
            category = input("Enter expense category : ").strip()
            if category:
                break
            print("Expense category cannot be empty.")

        while True:
            try:
                amount = float(input("Enter expense amount : "))
                if not math.isfinite(amount):
                    print("Please enter a valid finite number.")
                elif amount <= 0:
                    print("Expense amount must be greater than zero.")
                else:
                    break
            except ValueError:
                print("Please enter a valid number for the amount.")

        expense = {
            "name": expense_name,
            "category": category,
            "amount": amount
        }


        expenses.append(expense)

        print("\nExpense added successfully!")

        total_expenses = 0
        for saved_expense in expenses:
            total_expenses += saved_expense["amount"]

        if total_expenses > budget:
            print(
                f"Warning: You are over budget by "
                f"₹{total_expenses - budget:.2f}."
            )
        elif total_expenses == budget:
            print("Warning: You have reached your monthly budget limit.")

    elif choice == "2":
        if len(expenses) == 0:
            print("\nNo expenses found.")

        else:
            print("\n========== ALL EXPENSES ==========")

            for expense in expenses:

            
                print(f"Name: {expense['name']}")
                print(f"Category: {expense['category']}")
                print(f"Amount: ₹{expense['amount']:.2f}")
                print("----------------------------------")
    # Step 6: Calculate Total Expenses
    elif choice == "3":

        total_expenses = 0

        for expense in expenses:
            total_expenses += expense["amount"]

        print(f"\nTotal Expenses: ₹{total_expenses:.2f}")


    

    elif choice == "4":

        total_expenses = 0

        for expense in expenses:

            total_expenses += expense['amount']

        remaining_budget = budget - total_expenses

        print(f"\nMonthly Budget: ₹{budget:.2f}")
        print(f"Total Expenses: ₹{total_expenses:.2f}")
        print(f"Remaining Budget: ₹{remaining_budget:.2f}")
        if remaining_budget < 0:
            print(f"Warning: You are over budget by ₹{-remaining_budget:.2f}.")
        elif remaining_budget == 0:
            print("Warning: You have reached your monthly budget limit.")
        
      # Step 8: Exit Application
    elif choice == "5":

        print("\nThank you for using Expense Tracker!")
        break

    # Step 9: Invalid Choice
    else:
        print("\nInvalid choice! Please try again.")







