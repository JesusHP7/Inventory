# control variables for the buckles of user enter validation
name = True
quantity = True
price = True

# ask to user for the product name into a bukle to validate user enter the correct string
while name:
    try:
        name = str(input("enter the product name: "))
        break
    except ValueError:
        print("enter a valid character")

# ask to user for the product quantity into a bukle to validate user enter the correct integer
while quantity:
    try:
        quantity = int(input("enter the product quantity: "))
        break
    except ValueError:
        print("ERROR, it is not a valid character, enter again")

# ask to user for the product price into a bukle to validate user enter the correct floating
while price:
    try:    
        price = float(input("enter the product price: "))
        break
    except ValueError:
        print("ERROR, it is not a valid character, enter again")

# math operation to calculate the purchase total
total_cost = (price * quantity)

# purchase summary
print (f"\nPURCHASE SUMMARY")
print (f"\nproduct name:", name)
print(f"\nproduct quantity:", quantity)
print(f"\nunit price: ${price}")
print (f"\ntotal purchase: ${total_cost}")

# This program manages the data entry for a product purchase.
# It utilizes 'while' loops and exception handling try - except to ensure the user enters valid values like Integer and Floating.
# Once the data is validated, it calculates the total cost and displays a detailed summary of the transaction in the console. 