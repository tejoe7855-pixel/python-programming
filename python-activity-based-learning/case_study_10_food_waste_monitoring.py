# Case Study 10: Food Waste Monitoring System
# Acceptable wastage limit is 10%. Records: day, prepared, served.

records = [
    ("Monday", 200, 185),
    ("Tuesday", 180, 150),
    ("Wednesday", 220, 215)
]
limit = 10

print("FOOD WASTE REPORT")
for day, prepared, served in records:
    if prepared <= 0 or served < 0 or served > prepared:
        print(day, "- Invalid record")
        continue

    leftover = prepared - served
    waste_percent = leftover / prepared * 100
    status = "High wastage" if waste_percent > limit else "Acceptable"
    print(f"{day}: Leftover = {leftover}, "
          f"Wastage = {waste_percent:.2f}% - {status}")
