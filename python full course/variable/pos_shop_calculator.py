# Build a small shop program

tax_rate = 0.075

num_items = int(input("How many item do you want to buy? "))

grand_total = 0


items_lists = []    # store item names
totals_lists   = [] # Store subtotal per item


for i in range(num_items):
    items_name  = input(f"\nEnter name of the item {i+1}: ")
    price   = float(input(f"Price of {items_name}: "))
    qty    =  int(input("Quantity: "))

    total = price * qty 
    grand_total += total

    # save item infor to lists 
    items_lists.append(items_name)
    items_lists.append(total)

#  Calculate tax and final total
tax_amount = grand_total * tax_rate
subtotal    = grand_total + tax_amount


print("\n ------ RECEIPT ------")
for i in range(num_items):
    print(f"{items_lists[i]}: {totals_lists[i]:.2f}")

print(f"\n Total before tax: {grand_total:.2f}")
print(f"Tax (7.5%): {tax_amount:.2f}")
print(f"Final Total: {subtotal:.2f}")