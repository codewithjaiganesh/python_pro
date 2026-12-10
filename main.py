i = 1
expenses = []
total = 0
while i <= 3:
    Expense = (input("enter the expense name: "))
    Amount = int(input("enter the amount you spent:"))
    exp_amout_01= {
    "Expense_name" :Expense ,
    "Amount"  : Amount}
    expenses.append(exp_amout_01)
    i += 1
print(expenses)

for x in expenses:
    total = expenses[x]["Amount"]
    total += total
print(total)
