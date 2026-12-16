import os
while True:
    print("1. Add student")
    print("2. View student records")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")
    if choice == '1':
        try:
            name = input("Enter name: ")
            age = int(input("Enter age: "))
            if age <= 0:
                raise ValueError("Age cannot be zero or negative.")
            marks = float(input("Enter marks: "))
            if marks < 0 or marks > 100:
                raise ValueError("Marks should be between 0 and 100.")

            with open("student_records.txt", "a") as file:
                file.write(f"Name: {name}\n")
                file.write(f"Age: {age}\n")
                file.write(f"Marks: {marks}\n")
                file.write("------------------------\n")
        except ValueError as e:
            print("Error:", e)
    elif choice == '2':
        if os.path.exists("student_records.txt"):
            with open("student_records.txt", "r") as file:
                content = file.read()
                print(content)
        else:
            print("File does not exist")
    elif choice == '3':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")



# name = str(input("Enter name: "))
# age = int(input("Enter age: "))
# marks = float(input("Enter marks: "))

# with open("student_records.txt", "a") as file:
#     file.write(f"Name: {name}\n")
#     file.write(f"Age: {age}\n")
#     file.write(f"Marks: {marks}\n")
#     file.write("------------------------\n")

# import os
# if os.path.exists("student_records.txt"):
#     with open("student_records.txt", "r") as file:
#         content = file.read()
#         print(content)
# else:
#     print("File does not exist")