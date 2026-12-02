# A function takes in an amount (which is the total sum of goods bought by a user), if the amount 
# is greater than 1000, a discount of 10% us removed, if the amount is between 5000 - 1000, a discount
# of 5% is removed, when the amount is below 5000, no discount is taken

# def discount():
#     amount = float(input("Enter amount: "))
    
#     if amount >= 10000:
#         discount = amount * 0.1
#         result = amount - discount
#         print(f"You are eligible for a discount of 10%,You are to pay {result}")
    
#     elif amount >=5000 and amount <= 10000:
#         discount = amount * 0.5
#         result = amount - discount
#         print(f"You are eligible for a discount of 5%, You are to pay {result}")
    
#     else:
#         print("You are not eligible for a discount")

# discount()


#  A shop owner sells items all day use a while loop to keep asking for the price of each items, 
# if price is 0, stop the loop, if the total price is greater than 10000 give 10 percent discount 
# if total price is less than 5000 give 5% discount then print final amount
def POS():
    while True:
        price = float(input("Enter price of each items: "))
        if price == 0:
            break
        elif price >= 10000:
            discount = price * 0.1
            final_price = price - discount
            print(f"You are elgible for a discount of 10% you are to pay {final_price}")
            break
        elif price >= 5000:
            discount = price * 0.5
            final_price = price - discount
            print(f"You are eligible for a discount of 5%, You are to pay {final_price}")
            break
        else:
            print(f"You are not eligble for a discount you are to pay {price}")
            break
POS()


