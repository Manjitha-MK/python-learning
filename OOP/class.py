class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks
    def display_info(self):
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)

student1 = Student("Alice", 24, 98)
student2 = Student("Bob", 23, 86)

student1.display_info()
print()
student2.display_info()

class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)

car1 = Vehicle("Toyota", "Yaris", 2018)
car2 = Vehicle("Honda", "Civic", 2024)
car3 = Vehicle("Ford", "Mustang", 2022)

car1.display_info()
print()
car2.display_info()
print()
car3.display_info()

# print("------------------------------------")

# print("Brand",car1.brand)
# print("Model",car1.model)
# print("Year",car1.year)

# print("------------------------------------")

# print("Brand",car2.brand)
# print("Model",car2.model)
# print("Year",car2.year)
