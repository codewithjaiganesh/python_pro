i = 1
expenses = []
total = 0
while i <= 3:
    name = (input("enter the expense name: "))
    amount = int(input("enter the amount you spent:"))
    exp_amout_01= {
    "name" : name ,
    "Amount"  : amount}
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

def add_expense_details(expense_name,amount,category="General"):
    print(f"=========\n {expense_name} : {amount} , {category}")

def calculate_total(*Amounts):
    return (sum(Amounts))

def add_expenses(**details):
    print(details)

def add_expense(expenses,name,amount):
    expenses_01={
        "name" :name,
        "amount" : amount
    }
    expenses.append(expenses_01)
    return expenses

def show_expenses(expenses):
    for x in expenses:
        name_exp = x["name"]
        amount_exp = x["amount"]
        print(f"The exp_name{name_exp} and the amount you spent{amount_exp}")

def calculate_total(expenses):
    total = 0
    for x in expenses:
        amount = x["amount"]
        total = total + amount 
        
    return total

while True :
    print("===========\n PERSONAL EXPENSE TRACKER\n=========== ")
    print("1.Add expesnse\n2.show expenses\n3.calculate total\n4. exit")
    user_choice = int(input("enter your choice:"))
    if(user_choice == 1):
        name = (input("enter the expense name: "))
        amount = int(input("enter the amount you spent:"))
        add_expense(expenses,name,amount)
    elif(user_choice == 2):
        show_expenses(expenses)
    elif(user_choice == 3):
        print(calculate_total(expenses))
    elif(user_choice == 4):
        print("thnk you!!!")
        break
    else:
        print("enter the right choice!!!")