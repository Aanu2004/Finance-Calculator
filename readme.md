# Personal Finance Calculator

A Python command-line program that turns your income, expenses and savings goal into a financial summary in rupees (₹).

## Run the Python program

Requires Python 3.6 or later. No extra packages are needed.

```bash
python app.py
```

Enter numbers without commas or currency symbols (for example `60000`). The number of months must be a whole number.

## Inputs

| Group | Fields |
|---|---|
| Personal and income | Full name, monthly salary, annual bonus, monthly side income |
| Monthly expenses | Rent, food, transport, utilities, entertainment |
| Savings goal | Current savings, target savings, months to reach goal |

## Calculations

| Result | Formula |
|---|---|
| Monthly bonus | annual bonus ÷ 12 |
| Total income | salary + monthly bonus + side income |
| Total expenses | rent + food + transport + utilities + entertainment |
| Monthly savings | total income − total expenses |
| Savings rate | monthly savings ÷ total income × 100 |
| Expense ratio | total expenses ÷ total income × 100 |
| Annual figures | monthly figure × 12 |
| Weekly figures | monthly figure × 12 ÷ 52 |
| Daily figures | monthly figure × 12 ÷ 365 |

## Sample output

For salary 60,000, annual bonus 48,000, side income 5,000, expenses of 18,000, 9,000, 4,000, 3,500 and 3,000, current savings 100,000, target 500,000 and 18 months:

| Result | Value |
|---|---|
| Total income | ₹69,000.00 |
| Total expenses | ₹37,500.00 |
| Monthly savings | ₹31,500.00 |
| Savings rate | 45.65% |
| Expense ratio | 54.35% |
| Annual savings | ₹378,000.00 |

## Known limitations

- The savings goal values are displayed only. The program does not calculate the monthly amount needed or whether the goal is achievable.
- Non-numeric input stops the Python program with an error.
- A total income of 0 causes a division-by-zero error in the Python program.
- Negative values are accepted.
- Rent and food percentages are calculated but not printed.
- Annual savings is printed twice.
