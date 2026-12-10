'''i = 1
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
print(f"===== EXPENSE SUMMARY =====\n")
for x in expenses:
    name_exp = x["Expense_name"]
    amount = x["Amount"]
    total =  total + amount
    print(f"{name_exp}: {amount}")
print(f"\n ---------------\n")
print(f"Total Expenses : {total}")


def add_expense(expense_name,amount,category="General"):
    print(f"=========\n {expense_name} : {amount} , {category}")
add_expense("luch",80)
add_expense("bus",70,"travel")
'''
def calculate_total(*Amounts):
    return (sum(Amounts))

a = calculate_total(100,50,25)
print(a)