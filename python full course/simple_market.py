# Project: Simple Market Checkout System
# Imagine you are building a small program for a shop cashier (like the work you once did as a cashier). 
# The program will help calculate a customer's bill.

items   = []
price   = []
# Step 1: Ask number of items and validate
items_no = int(input("How many item do you want to buy? "))

while items_no <= 0:
    print("Number must be greater than 0.")
    items_no = int(input("How many items do you want to buy? "))

# step 2: Collection item information
for i in range(items_no):          # <- use items_no, not items          
    items_name = input(f"Enter name of item {i+1}: ")
    items_price = int(input(f"Enter price of {items_name}: "))

    items.append(items_name)
    price.append(items_price)

# Step 3:Print items with prices
print("\nItems Purchased:")
for i in range(len(items)):
    print(f"{i+1}. {items[i]} - ₦{price[i]}")