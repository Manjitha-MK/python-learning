balance = 10000

while True:
    print("\n===== Welcome to the Bank Account System =====\n")
    print("1. Check Balance:")
    print("2. Deposit Money:")
    print("3. Withdraw Money:")
    print("4. Exit\n")

    chroice = input("Enter your choice (1-4): ")

    if chroice == '1':
        print("Your current balance is:", balance)
    elif chroice == '2':
        try:
            deposit_ammount = float(input("Enter the amount to deposit: "))
            if deposit_ammount < 0:
                raise ValueError("Deposit amount must be greater than 0.")
            balance += deposit_ammount
            print("Deposit successful. New balance:", balance)

        except ValueError as ve:
            print("Error:", ve)

    elif chroice == '3':
        try:
            withdrawel_amount = float(input("Enter the amount to withdraw: "))
            if withdrawel_amount < 0:
                raise ValueError("Withdrawal amount must be greater than 0.")
            if withdrawel_amount > balance:
                raise ValueError("Insufficient funds for this withdrawal.")
            balance -= withdrawel_amount
            print("Withdrawal successful. Remaining balance:", balance)
        except ValueError as ve:
            print("Error:", ve)
    elif chroice == '4':
        print("Thank you for using the Bank Account System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")