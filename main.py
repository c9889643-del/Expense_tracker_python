import json
expenses = []
try:
    with open("expenses_pro.json", "r") as file:
        expenses = json.load(file)
except:
    pass
def show_menu():
    print("1 > add expense")
    print("2 > show summary")
    print("3 > Filter by category")
    print("4 > delete expense")
    print("5 > save and exit")
def add_expense():
    description = input("description: ")
    amount = float(input("precio: "))
    category = input("category: ")
    new_expense = {
        "description": description, 
        "amount": amount, 
        "category": category
    }
    expenses.append(new_expense)
    print("exito")
def filter_by_category():
    target = input("category to search: ")
    for ex in expenses:
        if ex["category"].lower() == target.lower():
            print(f"{ex['description']}{ex['amount']}")
def show_summary():
    total = 0
    for ex in expenses:
        print(f"description is: {ex['description']}category is: {ex['category']}:{ex['amount']}")
        total = total + ex["amount"]
    print(f"total spent: {total}")
def delete_expense():
    for i, ex in enumerate(expenses):
        print(f"{i} - {ex['description']}")
    index = int(input("Number to delete: "))
    expenses.pop(index)
    print("expense deleted")
option = 0
while option != 5:
    show_menu()
    try:
        option = int(input("elige: "))
    except:
        print("usa numeros!")
        continue
    if option == 1:
        add_expense()
    elif option == 2:
        show_summary()
    elif option == 3:
        filter_by_category()
    elif option == 4:
        delete_expense()
    elif option == 5:
        print("goodbye")
        with open("expenses_pro.json", "w") as file:
            json.dump(expenses, file)
            print("expenses saved")
