print("========================================")
print("       PERSONAL FINANCE CALCULATOR")
print("========================================")

# Personal & Income Details
name = input("Enter your full name: ")
salary = float(input("Enter monthly salary: "))
annual_bonus = float(input("Enter annual bonus: "))
side_income = float(input("Enter monthly side income: "))

# Monthly Expense Details
rent = float(input("Enter monthly rent: "))
food = float(input("Enter monthly food budget: "))
transport = float(input("Enter monthly transport cost: "))
utilities = float(input("Enter monthly utilities: "))
entertainment = float(input("Enter monthly entertainment budget: "))

# Savings Goal Details
current_savings = float(input("Enter current savings: "))
target_savings = float(input("Enter target savings: "))
months_goal = int(input("Enter number of months to reach goal: "))

# Processing

# Monthly Bonus
monthly_bonus = annual_bonus / 12

# Total Monthly Income
total_income = salary + monthly_bonus + side_income

# Total Monthly Expenses
total_expenses = rent + food + transport + utilities + entertainment

# Monthly Savings
monthly_savings = total_income - total_expenses

# Annual Calculations
annual_income = total_income * 12
annual_expenses = total_expenses * 12
annual_savings = monthly_savings * 12
rent_percentage = (rent / total_income) * 100
food_percentage = (food / total_income) * 100
savings_percentage = (monthly_savings / total_income) * 100
expense_ratio = (total_expenses / total_income) * 100

# Savings Goal Calculations
weekly_income = total_income * 12 / 52
weekly_expenses = total_expenses * 12 / 52

daily_income = total_income * 12 / 365
daily_expenses = total_expenses * 12 / 365

print("\n========================================")
print("          FINANCIAL SUMMARY")
print("========================================")
print("Name:", name)
print("\n-------- INCOME BREAKDOWN --------")
print(f"Salary:          ₹{salary:,.2f}")
print(f"Monthly Bonus:   ₹{monthly_bonus:,.2f}")
print(f"Side Income:     ₹{side_income:,.2f}")
print(f"Total Income:    ₹{total_income:,.2f}")
print("\n-------- EXPENSE BREAKDOWN --------")
print(f"Rent:            ₹{rent:,.2f}")
print(f"Food:            ₹{food:,.2f}")
print(f"Transport:       ₹{transport:,.2f}")
print(f"Utilities:       ₹{utilities:,.2f}")
print(f"Entertainment:   ₹{entertainment:,.2f}")
print(f"Total Expenses:  ₹{total_expenses:,.2f}")
print("\n-------- SAVINGS & ANALYSIS --------")
print(f"Monthly Savings: ₹{monthly_savings:,.2f}")
print(f"Savings Rate:    {savings_percentage:.2f}%")
print(f"Expense Ratio:   {expense_ratio:.2f}%")
print(f"Annual Savings:  ₹{annual_savings:,.2f}")
print("\n-------- SAVINGS GOAL PLANNING --------")
print(f"Current Savings: ₹{current_savings:,.2f}")
print(f"Target Savings:  ₹{target_savings:,.2f}")
print(f"Desired Time:    {months_goal} months")
print("\n-------- WEEKLY & DAILY VIEW --------")
print(f"Weekly Income:   ₹{weekly_income:,.2f}")
print(f"Weekly Expenses: ₹{weekly_expenses:,.2f}")
print(f"Daily Income:    ₹{daily_income:,.2f}")
print(f"Daily Expenses:  ₹{daily_expenses:,.2f}")

print("\n-------- ANNUAL OVERVIEW --------")
print(f"Annual Income:   ₹{annual_income:,.2f}")
print(f"Annual Expenses: ₹{annual_expenses:,.2f}")
print(f"Annual Savings:  ₹{annual_savings:,.2f}")

print("\n========================================")
print("       CALCULATION COMPLETED")
print("========================================")