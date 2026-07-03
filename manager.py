import json
from student import Student

class StudentManager:
    def __init__(self):
        self.file = "students.json"

    def load_students(self):
        with open(self.file, "r") as f:
            return json.load(f)

    def save_students(self, students):
        with open(self.file, "w") as f:
            json.dump(students, f, indent=4)

    def add_student(self):
        students = self.load_students()

        student_id = input("Enter Student ID: ")

        for s in students:
            if s["id"] == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        student = Student(student_id, name, grade)

        students.append(student.to_dict())
        self.save_students(students)

        print("Student Added Successfully!")

    def view_students(self):
        students = self.load_students()

        if not students:
            print("No students found.")
            return

        for s in students:
            print("---------------------")
            print("ID:", s["id"])
            print("Name:", s["name"])
            print("Grade:", s["grade"])

    def delete_student(self):
        students = self.load_students()

        student_id = input("Enter Student ID to delete: ")

        students = [s for s in students if s["id"] != student_id]

        self.save_students(students)

        print("Student Deleted Successfully!")

    def update_student(self):
        students = self.load_students()

        student_id = input("Enter Student ID to update: ")

        for s in students:
            if s["id"] == student_id:
                s["name"] = input("Enter New Name: ")
                s["grade"] = input("Enter New Grade: ")

                self.save_students(students)
                print("Student Updated Successfully!")
                return

        print("Student Not Found!")