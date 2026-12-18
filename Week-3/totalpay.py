subtotal = 0.0

while True:
    name = input("Enter product name:")
    price = float(input("Enter price for {name}: "))

    #check for valid price
    if price >= 0:
        subtotal += price
    else:
        print("Invalid price detected skipping this item.")
    if input("Add another product? (y/n): ").lower() =='n':
        break

#calculate tax
tax_rate = 0.13
tax_amount = subtotal * tax_rate
total = subtotal + tax_amount

#check for delivery
delivery_fee = 0
delivery_choice = input("Do you want delivery? (+100 fee) (y/n): ").lower()
if delivery_choice == 'y':
    delivery_fee = 100
    total += delivery_fee

#final output
print("-" * 30)
print(f"subtotal:     ${subtotal:,.2f}")
print(f"Tax (13%):    ${tax_amount:,.2f}")
print(f"Delivery:     ${delivery_fee:,.2f}")
print(f"Grand Total:  ${total:,.2f}")



