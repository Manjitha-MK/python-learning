try:
    with open("new_file.txt", "x") as file:
        file.write("Learning Python is fun!")
        print("file created successfully")
except FileExistsError:
    print("File already exists")