expensess=[]
def add_expense():
    expenses={}
    id=int(input("enter id:"))
    if(len(expensess)!=0):
        for expense in expensess:
            for j,k in expense.items():
                if(j=="id"):
                    if(k==id):
                        print("id already exists")
                        return 
    expenses.update({"id":id})
    date=input("enter date with   format if 'DD-MM-YYYY':")
    expenses.update({"date": date})
    category=input("enter category:") 
    if(len(category)!=0):
        expenses.update({"category":category})
    if(len(category)==0):
        expenses.update({"category":"Empty"})
    amount=int(input("enter ammount:"))
    if(amount>0):
        expenses.update({"amount": amount})
    description=input("enter description:")
    if(len(description)==0):
        expenses.update({"description":"No Description"})
    else:
        expenses.update({"description":description})
    expensess.append(expenses)
def print_expenses():
    for i in expensess:
        print("ID:", i["id"])
        print("Date:", i["date"])
        print("Category:", i["category"])
        print("Amount:", i["amount"])
        print("Description:", i["description"])
        print("------------------------------")
    
def view_expenses():
    if(len(expensess)==0):
        print("no expenses found")
    else:
            print_expenses()
            print("------------------------------")
def search_expense():
    search = int(input("enter id to search the data:"))
    for i in expensess:
        if i["id"] == search:
            print("ID:", i["id"])
            print("Date:", i["date"])
            print("Category:", i["category"])
            print("Amount:", i["amount"])
            print("Description:", i["description"])
            return
    print("expense not found")
        
def delete_expenses():
    id_del=int(input("enter id to delete data:"))
    for i in expensess:
        if(i["id"]==id_del):
            expensess.remove(i)
            print("Expense Deleted Sucessfully")
            return
    print("Expense not found")
def update_expense():
    id_upd=int(input("enter id to update:"))
    for i in expensess:
        if(i["id"]==id_upd): 
            date =input("enter date in form of 'dd-mm-yyyy' ")
            i["date"]=date
            category=input("enter category")
            i["category"]=category
            amount=int(input("enter ammount:"))
            if(amount>0):
                i["amount"]=amount
            description=input("enter description:")
            if(len(description)==0):
                i["description"]="No Description"
            else:
                i["description"]=description
            print("updated sucesss fully")
            return
       
    print("Expense not found")
try:
    while True:
        print("==========Expense Tracker==============")
        print("1. Add Expense\n2. View Expenses\n3. Search Expense\n4. Update Expense\n5. Delete Expense\n6. Exit")
        option=int(input("enter your option:"))
        if(option==1):
            add_expense()
        elif(option==2):
            view_expenses()
        elif(option==3):
            search_expense()
        elif(option==4):
            update_expense()
        elif(option==5):
            delete_expenses()
        elif(option==6):
            print("👋 Thank you for using Expense Tracker")
            break
        else:
            print("invalid option")
except ValueError:
    print("entered invalid option")
        