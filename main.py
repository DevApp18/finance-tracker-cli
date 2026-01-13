# Expense Tracker Project

expenses = []  #list of all expenses in form of dictionaries

print("Welcome to Expense Tracker")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Total Spending")
    print("4. Exit")
    choice = int(input("Please enter your choice (1-4): "))

    if(choice==1):
        date = input("Enter expense date: ")
        category = input("Enter expense category (food, travel, rent etc.): ")
        description = input("Enter details as a notes: ")
        amount = float(input("Enter expense amount: "))

        expense = {
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expenses.append(expense)
        print("\nExpense added successfully")
    elif(choice == 2):
        if(len(expenses)==0):
            print("No expenses recorded yet")
        else:
            print("====Expense List====")
            count=1
            for exp in expenses:
                print(f"{count}-> {exp["date"]} | {exp["category"]} | {exp["description"]} | {exp["amount"]}")
                count = count+1
    elif(choice==3):
        total = 0
        for exp in expenses:
            total = total + exp["amount"]
        print("Total Spending Amount is ",total)

    elif(choice==4):
        print("Thank You for using this app")
        break
    else:
        print("Invalid Choice, Try Again")


