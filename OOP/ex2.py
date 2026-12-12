class Students:
    School = "NIBM"
    tot_students = 0

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks
        Students.tot_students += 1

    @classmethod
    def get_total_students(cls):
        return cls.tot_students

    @staticmethod
    def check_pass(marks):
        if marks >= 50:
            return "Pass"
        else:
            return "Fail"

    def display_info(self):
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("School:", self.School)

st1 = Students("Amal", 23, 59)
st2 = Students("Kamal", 23, 43)
st3 = Students("Nimal", 23, 77)

st1.display_info()
print()
st2.display_info()
print()
st3.display_info()
print()

print("Total students:", Students.get_total_students())
print()

print(st1.name,":", Students.check_pass(st1.marks))
print(st2.name,":", Students.check_pass(st2.marks))
print(st3.name,":", Students.check_pass(st3.marks))