# sales performance
sales_list= []

def add_newS():
    products= input("Enter the name of the product: ")
    region= input("Enter the name of the region: ")
    sales_figures= float(input("Enter the sales figure: "))
    sales_record= [products, region, sales_figures]
    sales_list.append(sales_record)
    print(f"the sales record is : {sales_list}")

def update_sales():
    products= input("Enter the updated sales figure: ")
    found= False
    for sales in sales_list:
        total= 0
        if sales[0]== products:
            print("SALES RECORD FOUND")
            sales_figure= float(input("Enter the updated sales figure: ")) 
            sales[2]== sales_figure
            found= True
            print(f"\nthe products is : {sales[0]}\nthe region is : {sales[1]}\nthe sales figures is : {sales[2]}")
    if not found:
        print("Sales record not found")
            
def total_average_sales():
    total=0
    for sales in sales_list:
        total+= sales[2]
        print(f"\n the total sale is : {total}")
        average_sales= total/len(sales_list)
        print(f"the average sale is: {average_sales}")

