# Case Study 3: Retail Billing with Multiple Discount Rules
# Three products; 10% discount when subtotal >= Rs. 2,000;
# 5% tax is applied after discount.

items = []
subtotal = 0.0

for i in range(3):
    print(f"\nProduct {i + 1}")
    name = input("Product name: ")
    price = float(input("Unit price: "))
    quantity = int(input("Quantity: "))

    if price < 0 or quantity < 0:
        print("Invalid price or quantity. This item is skipped.")
        continue

    amount = price * quantity
    items.append((name, price, quantity, amount))
    subtotal += amount

discount = subtotal * 0.10 if subtotal >= 2000 else 0
taxable_amount = subtotal - discount
tax = taxable_amount * 0.05
final_amount = taxable_amount + tax

print("\nRETAIL INVOICE")
for name, price, quantity, amount in items:
    print(f"{name}: {quantity} x Rs. {price:.2f} = Rs. {amount:.2f}")
print(f"Subtotal: Rs. {subtotal:.2f}")
print(f"Discount: Rs. {discount:.2f}")
print(f"Tax: Rs. {tax:.2f}")
print(f"Final amount: Rs. {final_amount:.2f}")
