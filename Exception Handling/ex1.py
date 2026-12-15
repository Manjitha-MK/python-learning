# try:
#     num1 = 20
#     num2 = 0

#     results = num1/num2
#     print(results)

# except:
#     print("Cannot devide by zero")

# print("Programe finished")

# try:
#     n1 = int(input("Enter first number: "))
#     n2 = int(input("Enter second number: "))

#     results = n1/n2
#     print(results)
# except ValueError:
#     print("please enter valid number")

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# print("Program finished")

numbers = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter the index of the number you want to access: "))
    print(numbers[index])

except IndexError:
    print("Index out of range. Please enter a valid index.")
except ValueError:
    print("Invalid input. Please enter a valid integer index.")