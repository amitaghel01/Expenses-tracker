# expance tracker project 1 

ExpensesList =[] #list of ExpensesList in form of dicionsry
print("Welcome to Expense Tracker :")

while True:
    print("====MENU====")
    print("1. Add ExpensesList")
    print("2. View total ExpensesList")
    print("3. View total spending")
    print("4. Exit")
     
    Choice = int(input("Please Enter your choice :"))
    # 1. Add expense
    if(Choice ==1):
        Date = input("Date of the expense :")
        Category = input("Enter category :")
        Description= input("Enter description :")
        Amount =float(input("Enter the amount :"))

        Expense = {
            "Date": Date,
            "Category": Category,
            "Description": Description,
            "Amount" : Amount 
        }

        ExpensesList.append(Expense)
        print("Expense is added succesfully")

    # 2. View all ExpensesList 
    elif(Choice==2):
        if(len(ExpensesList)==0):
            print("No ExpensesList.")
        else:
            print("=====YOUR ExpensesList====")
            count = 1
            for eachexpense in ExpensesList:
                print(f"Expense number {count} -> {eachexpense["Date"]},{eachexpense["Category"]},{eachexpense["Description"]},{eachexpense["Amount"]}")
                count +=1 

    # 3. View total spending
    elif(Choice ==3):
        total = 0 
        for eachexpense in ExpensesList:
            total = total + eachexpense["Amount"]

        print("\n Total Spending =", total)

    # Exit
    elif(Choice==4):
        print("Thank you for visiting the system")
        break
    else:
        print("Invalid choice")