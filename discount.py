def calculate_discount(price, discount_percent):
    """"calculate the final price after apply discount"""

   #if discount is 20% or higher

    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        derived_price = price - discount_amount
        return derived_price
    
    
    else:
        #if discount is less than 20%
        return price
    
#prompting the user to enter the origianl_price of the item

original_price = float(input("Enter the price: "))
discount_percent = float(input("Enter the discount_percent: "))

derived_price = calculate_discount(original_price, discount_percent)

if discount_percent >= 20:
    print(f"You have a discount: {derived_price}")

else:
    print(f"No discount!: {derived_price}")



