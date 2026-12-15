class Student:
    students = []
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks
        Student.students.append(self)

    def display_info(self):
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)

    @classmethod
    def search_student(cls,name):
        for student in cls.students:
            if student.name == name:
                return student.display_info()

        print(f"Student with name '{name}' not found.")

    @classmethod
    def add_student(cls, name, age, marks):
        new_student = cls(name, age, marks)
        print(f"Student '{name}' added successfully.")
        return new_student

    @classmethod
    def update_student(cls, name, new_marks):
        for student in cls.students:
            if student.name == name:
                student.marks = new_marks
                print(f"Marks for student '{name}' updated to {new_marks}.")
                return
        print(f"Student with name '{name}' not found.")

    @classmethod
    def delete_student(cls, name):
        for student in cls.students:
            if student.name == name:
                cls.students.remove(student)
                print(f"Student '{name}' deleted successfully.")
                return
        print(f"Student with name '{name}' not found.")

    @classmethod
    def calculate_avg(cls):
        if not cls.students:
            print("No students available to calculate average.")
            return 0
        total_marks = sum(student.marks for student in cls.students)
        avg_marks = total_marks / len(cls.students)
        return avg_marks

st1 = Student("Amal", 23, 85)
st2 = Student("Kamal", 24, 92)
st3 = Student("Nimal", 22, 78)

# for student in Student.students:
#     student.display_info()
#     print()

Student.search_student("Kamal")
Student.search_student("Saman")
Student.add_student("Saman", 25, 88)
Student.add_student("Nimal", 22, 78)  # Adding a student with the same name as an existing student
Student.update_student("Amal", 90)
Student.update_student("Ravi", 80)  # Trying to update a non-existing student
Student.delete_student("Nimal")
Student.delete_student("Ravi")  # Trying to delete a non-existing student
print(f"Average marks: {Student.calculate_avg()}")
for student in Student.students:
    student.display_info()
    print()