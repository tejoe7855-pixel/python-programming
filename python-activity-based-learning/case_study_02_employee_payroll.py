# Case Study 2: Employee Payroll and Deduction Analysis
# HRA = 20% of basic pay; travel allowance = Rs. 1,500;
# overtime = Rs. 200/hour; deduction = 10% of gross salary.

name = input("Enter employee name: ")
basic = float(input("Enter basic pay: "))
overtime_hours = float(input("Enter overtime hours: "))

if basic < 0 or overtime_hours < 0:
    print("Invalid salary or overtime.")
else:
    hra = basic * 0.20
    travel = 1500
    overtime_pay = overtime_hours * 200
    gross = basic + hra + travel + overtime_pay
    deduction = gross * 0.10
    net_salary = gross - deduction

    print("\nEMPLOYEE PAYSLIP")
    print("Employee:", name)
    print(f"Basic pay: Rs. {basic:.2f}")
    print(f"HRA: Rs. {hra:.2f}")
    print(f"Travel allowance: Rs. {travel:.2f}")
    print(f"Overtime pay: Rs. {overtime_pay:.2f}")
    print(f"Gross salary: Rs. {gross:.2f}")
    print(f"Deduction: Rs. {deduction:.2f}")
    print(f"Net salary: Rs. {net_salary:.2f}")
