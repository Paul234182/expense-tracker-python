# creating an empty list and assigning it to expenses
expenses=[]
def add_expenses():
    expense_id= input("Enter the expense id: ")
    Category= input("Enter the category: ")
    Description= input("Enter the description: ")
                              
    Amount= int(input("Enter the amount: "))
    Date= input("Enter the date: ")
    expense_record= [expense_id, Category, Description, Amount, Date]
    # adding the whole record to the empty list thereby creating a 2D list that is list inside another list
    expenses.append(expense_record)
    # Display the records of the expense that is in form of a 2D list
    print(f"expense record has been created successfully: {expenses}")

def view_expenses():
    print(f"\n------DISPLAY RECORD--------")
    # validation of the expense record
    if len(expenses)== 0:
        print("Expense record not found")
        return
    # display the expense record neatly and accurately
    for exp in expenses:
        print(f"\n the expense id is : {exp[0]}\n the category is : {exp[1]}\n the description is: {exp[2]}\n the amount is : {exp[3]}\n the date is : {exp[4]}")
    
    

def update_expense():
    print(f"\n------UPDATED RECORD-------")
    # this is more of like the updated expense id 
    expense_id= input("Enter the  expense id to update: ")
    found= False # by default it is meant to be false because nothing has been found yet
    for expense in expenses:
        # using the if statement condition together with the expense id as a tool or driver  to update the records
        if expense[0]== expense_id :
            
            expense[1]= input("Enter the updated category: ")
            expense[2]= input("Enter the updated description: ") 
            expense[3]= int(input("Enter the updated amount: "))
            expense[4]= input("Enter the updated date: ")
            found= True
            print("expense record has been found")
    # if the record is not found, it displays this result below
    if not found:
            print("expense record not found")
        
    

def delete_expense():

    print(f"\n--------DELETE UNWANTED RECORDS----------")
    # it is the record that needs to be deleted using the expense id as a yardstick more of like the search variable
    deleted_expensesid= input("Enter the  expense id to delete: ")
    found= False
    for ex in expenses:
        # the if condition states that if the id tallies with the id in the record, delete that particular record entirely using the .remove()
        if ex[0]== deleted_expensesid:
            expenses.remove(ex)
            found= True
            print("the record has been deleted")

    if not found:
            
            print("record wasn't found")
    
    
                         

def summary():
    print(f"\n--------SUMMARY REPORT--------------")
    # initializing a counter for total
    total= 0
    # initializing an empty dictionary to categories expense by each of the category
    category_total= {}
    for expense in expenses:
        Category= expense[1]
        amount = expense[3]
        total+= amount
    
        if Category in category_total:
            category_total[Category]+= amount
        else:
            category_total[Category]= amount
    print(f"the total for each category is : {total}")
    print(f"\n----By category-------")
    for categories, amounts in category_total.items():
        print(f" {categories}: {amounts}")

        
def menu():
    running_program= True
    # it allows the program t keep running so long as it is true and here it gives the users the leverage to select whatever option they want 
    while running_program:
        print(f"\n-------EXPENSE MANAGEMENT SYSTEM-----------")
        print(f"\n1. add expenses\n2. view expense\n3. update expense.\n4. delete expense\n5. summary\n6. exit ")
        Choices= input("Enter the available options: ")
        if Choices== "1":
            add_expenses()
        elif Choices== "2":
            view_expenses()
        elif Choices== "3":
            update_expense()
        elif Choices== "4":
            delete_expense()
        elif Choices== "5":
            summary()
        elif Choices== "6":
            print("successfully exited")
            running_program= False
        else:
            print("invalid record")
# calling out the function
menu()
   

           

   
        


         
        
        
        
            

            
        
      
        
        
   
    


        


