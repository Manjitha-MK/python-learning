# try:
#     n1 = int(input("Enter first number: "))
#     n2 = int(input("Enter second number: "))

#     results = n1/n2

# except ValueError:
#     print("Please enter valid numbers.")
# except ZeroDivisionError:
#     print("Cannot divide by zero.")

# else:
#     print(f"The result of {n1} divided by {n2} is: {results}")
#     print("Calculation successful.")

try:
    age = int(input("Enter your age: "))

except ValueError:
    print("Invalid input. Please enter a valid integer for age.")

finally:
    print("Thank you for using the age input program.")


try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    results = num1 / num2
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print(f"The result of {num1} divided by {num2} is: {results}")
finally:
    print("Calculation attempt finished.")