# Case Study 6: Warehouse Inventory Reconciliation
# Record format: (product, opening, received, dispatched, recorded closing)
# Target stock is 20 units.

products = [
    ("Keyboard", 50, 20, 30, 40),
    ("Mouse", 40, 10, 35, 14),
    ("Monitor", 25, 5, 10, 20)
]

print("INVENTORY RECONCILIATION")
print(f"{'Product':<10}{'Expected':<10}{'Recorded':<10}{'Difference':<12}{'Reorder'}")

for name, opening, received, dispatched, recorded in products:
    expected = opening + received - dispatched
    difference = recorded - expected
    reorder = max(20 - expected, 0)

    print(f"{name:<10}{expected:<10}{recorded:<10}{difference:<12}{reorder}")
    if difference != 0:
        print("  -> Discrepancy detected")
