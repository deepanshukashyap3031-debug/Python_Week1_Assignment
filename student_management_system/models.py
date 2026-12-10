import json
from pathlib import Path
DATA_FILE = Path(__file__).with_name("students.json")
class Student:
    def __init__(self, student_id, name, age, course, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

class StudentManager:
    
    def sort_students_by_marks(self):
        """Display students sorted by marks (highest first)."""

        if not self.students:
            print("No student records available.")
            return

        sorted_students = sorted(
            self.students,
            key=lambda student: student.marks,
            reverse=True
        )

        print("\n===== Students Sorted by Marks =====")

        for student in sorted_students:
            print(
                f"ID: {student.student_id} | "
                f"Name: {student.name} | "
                f"Marks: {student.marks}"
            )
            
    def calculate_average_marks(self):
        """Calculate average marks of all students."""

        if not self.students:
            print("No student records available.")
            return

        total_marks = sum(
            student.marks for student in self.students
        )

        average = total_marks / len(self.students)

        print("\n===== Average Student Marks =====")
        print(f"Total Students : {len(self.students)}")
        print(f"Average Marks  : {average:.2f}")
        
    def display_top_student(self):
        """Display the student with the highest marks."""

        if not self.students:
            print("No student records available.")
            return

        top_student = max(
            self.students,
            key=lambda student: student.marks
        )

        print("\n===== Top Performing Student =====")
        print(f"Student ID : {top_student.student_id}")
        print(f"Name       : {top_student.name}")
        print(f"Course     : {top_student.course}")
        print(f"Marks      : {top_student.marks}")
        
    def sort_students_by_name(self):
        """Display students sorted alphabetically by name."""

        if not self.students:
            print("No student records available.")
            return

        sorted_students = sorted(
            self.students,
            key=lambda student: student.name.lower()
        )

        print("\n===== Students Sorted by Name =====")

        for student in sorted_students:
            print(
                f"ID: {student.student_id} | "
                f"Name: {student.name} | "
                f"Marks: {student.marks}"
            )



    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        for student in self.students:
            print("--------------------------------")
            print(f"ID     : {student.student_id}")
            print(f"Name   : {student.name}")
            print(f"Age    : {student.age}")
            print(f"Course : {student.course}")
            print(f"Marks  : {student.marks}")
            print("--------------------------------")

    def search_student(self, search_term):
        for student in self.students:
            if (str(student.student_id) == search_term or
                    student.name.lower() == search_term.lower()):

                print("\nStudent Found!")
                print(f"ID     : {student.student_id}")
                print(f"Name   : {student.name}")
                print(f"Age    : {student.age}")
                print(f"Course : {student.course}")
                print(f"Marks  : {student.marks}")
                return

        print("Student not found!")

    
    def update_student(self, student_id):

      for student in self.students:

        if str(student.student_id) == student_id:

            print("\n===== Update Student Details =====")
            print("Leave blank to keep old value.")

            new_name = input(
                f"Current Name ({student.name}): "
            ).strip()

            if new_name:
                student.name = new_name

            while True:
                new_age = input(
                    f"Current Age ({student.age}): "
                ).strip()

                if not new_age:
                    break

                try:
                    age = int(new_age)

                    if age > 0:
                        student.age = age
                        break

                    print("Age must be greater than zero.")

                except ValueError:
                    print("Enter a valid age.")

            new_course = input(
                f"Current Course ({student.course}): "
            ).strip()

            if new_course:
                student.course = new_course

            while True:
                new_marks = input(
                    f"Current Marks ({student.marks}): "
                ).strip()

                if not new_marks:
                    break

                try:
                    marks = float(new_marks)

                    if 0 <= marks <= 100:
                        student.marks = marks
                        break

                    print("Marks must be between 0 and 100.")

                except ValueError:
                    print("Enter valid marks.")

            print("\nStudent updated successfully!")
            return

    


    def delete_student(self, student_id):
        for student in self.students:

            if str(student.student_id) == student_id:

                print("\n===== Student Record Found =====")
                print(f"Student ID   : {student.student_id}")
                print(f"Student Name : {student.name}")

                confirmation = input(
                    "Are you sure you want to delete? (yes/no): "
                ).strip().lower()

                if confirmation == "yes":
                    self.students.remove(student)
                    print("Student record deleted successfully!")

                elif confirmation == "no":
                    print("Delete operation cancelled.")

                else:
                    print("Invalid choice. Record was not deleted.")

                return

        print("Student ID not found!")
    
    def save_to_file(self):
        student_data = []

        for student in self.students:
            student_data.append({
                "student_id": student.student_id,
                "name": student.name,
                "age": student.age,
                "course": student.course,
                "marks": student.marks
            })

        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(student_data, file, indent=4)

        print("Student records saved successfully!")

    def load_from_file(self):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                student_data = json.load(file)

            self.students = []

            for data in student_data:
                student = Student(
                    data["student_id"],
                    data["name"],
                    int(data["age"]),
                    data["course"],
                    float(data["marks"])
                )

                self.students.append(student)

            print("Student records loaded successfully!")

        except FileNotFoundError:
            self.students = []
            print("No previous records found. Starting fresh.")

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            self.students = []
            print(f"Error loading student data: {error}")
