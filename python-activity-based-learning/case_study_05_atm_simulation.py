# Case Study 5: ATM Transaction Sequence Simulation
# Opening balance: Rs. 5,000. D = deposit, W = withdrawal.

balance = 5000.0
deposit_count = 0
withdrawal_count = 0

n = int(input("Number of transactions: "))
if n < 0:
    print("Invalid number of transactions.")
else:
    for i in range(n):
        print(f"\nTransaction {i + 1}")
        kind = input("Transaction type (D/W): ").strip().upper()
        amount = float(input("Amount: "))

        if amount <= 0:
            print("Invalid amount.")
        elif kind == "D":
            balance += amount
            deposit_count += 1
            print("Deposit successful.")
        elif kind == "W":
            if amount <= balance:
                balance -= amount
                withdrawal_count += 1
                print("Withdrawal successful.")
            else:
                print("Insufficient balance.")
        else:
            print("Invalid transaction type.")

    print("\nATM SUMMARY")
    print(f"Final balance: Rs. {balance:.2f}")
    print("Deposits accepted:", deposit_count)
    print("Withdrawals accepted:", withdrawal_count)
