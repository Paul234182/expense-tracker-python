employee_data= []
def add_newE():
    
    Id= input("Enter the id of the employee: ")
    Employee= input("Enter the employee name: ")
    Base_salary= float(input("Enter the base salary: "))
    bonus= float(input("Enter the bonus: "))
    total_salary= Base_salary + bonus
    
    employee_record= [Id,Employee,Base_salary, bonus, total_salary]
    employee_data.append(employee_record)
    print(f"\n The Employees various records are: {employee_data}")

def view_records():
    if len(employee_data)== 0:
        print("invalid records")
        return
    for employees in employee_data:
        print(f"\n the employee id is:{employees[0]}\n the employee name is: {employees[1]}\n the base salary is : {employees[2]}\n the bonus: {employees[3]}\n the total salary is : {employees[4]} ")

        



def update_bonus():
    id= input("Enter the updated id of the employee: ") 
    found= False
    for employees in employee_data:
        if employees[0]== id:
            print("record found and updated successfully")
            bonus= float(input("Enter the updated bonus: "))
            employees[3]== bonus
            print(f"the updated bonus is: {bonus}")
            
            
            employees[4]= employees[2] + bonus
            found= True
            print(f"\n the updated total salary is: ${employees[4]:.2f}")
            print(f"\nthe employee id is:{employees[0]}\n the employee name is: {employees[1]}\n the base salary is : {employees[2]}\n the bonus: {employees[3]}\n the total salary is : ${employees[4]:.2f}  ")

    if not found:
        print(f"the bonus record not found")

        
            

        
        
           
           
   

def total_salaries():
    total_payroll=0
    for employees in employee_data:
        total= employees[4]
        total_payroll+= total
        print(f"\n the total payroll is : ${total_payroll:.2f}")
    
def menu_system():
    running_program= True
    
    while running_program:
        print(f"\n-----EMPLOYEE SALARY AND BONUS MANAGEMENT PROGRAM-------------")
        print(f"\n 1. Add new employee\n 2. view the record\n3. update bonus\n4. generate report\n5. exit")
        choice= input("Enter the correct options: ")
        if choice== "1":
            add_newE()
        elif choice == "2":
            view_records()
        elif choice == "3":
            update_bonus()
        elif choice == "4":
            total_salaries()
        elif choice == "5":
            print(f"thanks for using the platform, you can now exit")
            running_program= False
        else:
            print("invalid record")
menu_system()
        
       

       

    



