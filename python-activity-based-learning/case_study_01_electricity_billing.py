# Case Study 1: Progressive Electricity Billing
# Slabs: first 100 units at Rs. 2/unit, next 100 at Rs. 3/unit,
# above 200 units at Rs. 5/unit. Fixed charge Rs. 50;
# Rs. 20 rebate when consumption is at most 100 units.

units = int(input("Enter units consumed: "))

if units < 0:
    print("Invalid units. Enter a non-negative value.")
else:
    slab1 = min(units, 100) * 2
    slab2 = min(max(units - 100, 0), 100) * 3
    slab3 = max(units - 200, 0) * 5
    fixed_charge = 50
    rebate = 20 if units <= 100 else 0
    total = slab1 + slab2 + slab3 + fixed_charge - rebate

    print("\nELECTRICITY BILL")
    print(f"First slab: Rs. {slab1:.2f}")
    print(f"Second slab: Rs. {slab2:.2f}")
    print(f"Third slab: Rs. {slab3:.2f}")
    print(f"Fixed charge: Rs. {fixed_charge:.2f}")
    print(f"Rebate: Rs. {rebate:.2f}")
    print(f"Total bill: Rs. {total:.2f}")
