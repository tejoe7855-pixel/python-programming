# Case Study 7: Student Marks Matrix Analysis
# Rows represent students; columns represent Maths, Physics, Python.

names = ["Asha", "Ravi", "Kiran"]
subjects = ["Maths", "Physics", "Python"]
marks = [
    [85, 78, 92],
    [72, 88, 81],
    [90, 84, 95]
]

totals = []
print("STUDENT PERFORMANCE")
for i in range(len(marks)):
    total = sum(marks[i])
    average = total / len(subjects)
    totals.append(total)
    print(f"{names[i]}: Total = {total}, Average = {average:.2f}")

print("\nSUBJECT AVERAGES")
for j in range(len(subjects)):
    subject_total = 0
    for i in range(len(marks)):
        subject_total += marks[i][j]
    print(f"{subjects[j]}: {subject_total / len(marks):.2f}")

top_index = totals.index(max(totals))
print("\nTop performer:", names[top_index])
