import sys

# 1. Get the input filename passed from the command line
if len(sys.argv) < 2:
    print("Usage: budget_analyser.exe <input_file>")
    sys.exit()

input_file = sys.argv[1]

# 2. Read the numbers from the input file into a list
expenses = []
try:
    with open(input_file, 'r') as file:
        for line in file:
            if line.strip() != "":
                expenses.append(float(line.strip()))
except FileNotFoundError:
    print("Error: Input file not found.")
    sys.exit()

# 3. Ask the user for their budget limit and an extra expense
budget_limit = float(input("Enter your monthly budget limit (£): "))
extra_expense = float(input("Enter any extra expense (£, or 0): "))

if extra_expense > 0:
    expenses.append(extra_expense)

# 4. Perform the calculations (Total, Average, and Remaining balance)
total_spent = sum(expenses)
average_spent = total_spent / len(expenses)
remaining = budget_limit - total_spent

# 5. Check if the user is within or over budget
if remaining >= 0:
    status = f"WITHIN BUDGET (£{remaining:.2f} left)"
else:
    status = f"OVER BUDGET (Over by £{abs(remaining):.2f})"

# 6. Write the final results to the output file
with open("budget_summary.txt", 'w', encoding='utf-8') as out_file:
    out_file.write("=== BUDGET SUMMARY ===\n")
    out_file.write(f"Budget Limit:    £{budget_limit:.2f}\n")
    out_file.write(f"Total Expenses:  £{total_spent:.2f}\n")
    out_file.write(f"Average Expense: £{average_spent:.2f}\n")
    out_file.write(f"Status:          {status}\n")

print("Summary saved to budget_summary.txt")