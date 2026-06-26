# creating an empty listand assigning it to product
product_data= []
def add_newproduct():

    name= input("Enter the name of the product: ")
    business_price= float(input("Enter the price of the product: "))
    competitor_price= float(input("Enter the price of the competitior: "))
    product_records= [name, business_price, competitor_price]
    product_data.append(product_records)
    print(f"new product has been added successfully with the records: {product_data}")

def update_prices():
    new_name= input("Enter the new name: ")
    new_price= float(input("Enter the new price of the product: "))
    for products in product_data:
        found= False
        if products[0]== new_name:
            products[1]== new_price

        
            print(f"the updated new price and name: {new_name: new_price}")
            found= True
    if not found:
        print(f" the price/name wasnt found") 

def compare_price():

    for products in product_data:
        name= products[0]
        business_price= products[1]
        competitor_price= products[2]
        price_diff= business_price-competitor_price
        print(f"the price different between business price and competitior price is: ${price_diff:.2f}")

        if price_diff > 0:
            print(f"the price is to high, consider lowering the price ")
        elif price_diff <0:
            print(f"the price is to low, consider highering the price ")
        else:
            print(f"the price is accurate and proportional")

def generate_report():
    higher=0
    lower=0
    eual=0
    

    for products in product_data:
        price_diff= products[1]- products[2]
        if price_diff > 0:
            higher+=1
        elif price_diff <0:
            lower+=1
        else:
            eual+=1

    




