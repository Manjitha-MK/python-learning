try:
    age = int(input("Enter your age: "))
    

    if age < 0:
        raise ValueError("Age cannot be negative.")
    print("Your age is:", age)
except ValueError as ve:
    print("Error:", ve)


set_balance = 1000

try:
    withdrawel_amount = float(input("Enter the amount to withdraw: "))
    if withdrawel_amount < 0:
        raise ValueError("Withdrawal amount must be greater than 0.")
    if withdrawel_amount > set_balance:
        raise ValueError("Insufficient funds for this withdrawal.")
    set_balance -= withdrawel_amount
    print("Withdrawal successful. Remaining balance:", set_balance)
except ValueError as ve:
    print("Error:", ve)