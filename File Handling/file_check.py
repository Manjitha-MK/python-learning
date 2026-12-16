import os

if os.path.exists("practice.txt"):
    print("File exists")
else:
    print("File does not exist")

try:
    with open("unknown_file.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found")