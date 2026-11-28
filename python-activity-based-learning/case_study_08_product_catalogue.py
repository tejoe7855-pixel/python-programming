# Case Study 8: Tuple-Based Product Catalogue Audit
# Reorder level is 10 units. Product tuple: ID, name, price, quantity.

products = [
    ("P101", "Pen Drive", 450.0, 8),
    ("P102", "Keyboard", 750.0, 15),
    ("P103", "Mouse", 300.0, 5),
    ("P104", "Webcam", 1200.0, 12)
]

total_value = 0.0
print("PRODUCT CATALOGUE AUDIT")

for product_id, name, price, quantity in products:
    if price < 0 or quantity < 0:
        print(product_id, "Invalid record")
        continue

    value = price * quantity
    total_value += value
    status = "REORDER" if quantity < 10 else "Sufficient"
    print(f"{product_id} {name}: Value Rs. {value:.2f} - {status}")

print(f"Total inventory value: Rs. {total_value:.2f}")
