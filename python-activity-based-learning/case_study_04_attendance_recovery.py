# Case Study 4: Attendance Recovery Computation
# Required attendance is 75%. Assumes the student attends every
# additional class without absence.

attended = int(input("Classes attended: "))
total = int(input("Total classes conducted: "))
required = 75

if total <= 0 or attended < 0 or attended > total:
    print("Invalid attendance details.")
else:
    percentage = attended / total * 100
    extra = 0

    while (attended + extra) / (total + extra) * 100 < required:
        extra += 1

    print(f"Current attendance: {percentage:.2f}%")
    if extra == 0:
        print("Already eligible.")
    else:
        print("Additional consecutive classes required:", extra)
    projected = (attended + extra) / (total + extra) * 100
    print(f"Projected attendance: {projected:.2f}%")
