class Students:
    school = "NIBM"
    tot_students = 0

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks
        Students.tot_students += 1

    def display_info(self):
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("School: ", self.school)


    

student1 = Students("Amal", 22, 88)
student2 = Students("Kamal", 21, 92)
student3 = Students("Nimal", 23, 95)



student1.display_info()
print()
student2.display_info()
print()
student3.display_info()
print()
print("Total Students:", Students.tot_students)

