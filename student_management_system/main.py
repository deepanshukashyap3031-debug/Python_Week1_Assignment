
from models import Student, StudentManager
from utils import get_valid_age, get_valid_marks



def add_student(manager):
    print("\n===== Add New Student =====")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    # Check duplicate ID
    for student in manager.students:
        if str(student.student_id) == student_id:
            print("This Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Student Name cannot be empty.")
        return

    age = get_valid_age()

    course = input("Enter Student Course: ").strip()

    if not course:
        print("Course cannot be empty.")
        return

    marks = get_valid_marks()

    student = Student(student_id, name, age, course, marks)

    manager.add_student(student)

def display_menu():
    print("\n" + "=" * 45)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort Students by Marks")
    print("7. Calculate Average Marks")
    print("8. Display Top-Performing Student")
    print("9. Sort Students by Name")
    print("10.Exit")

    print("=" * 45)
def main():

    manager = StudentManager()

    # Load previous student records
    manager.load_from_file()

    while True:
        display_menu()

        choice = input("Enter your choice (1-10): ").strip()

        if choice == "1":

            add_student(manager)
            manager.save_to_file()

        elif choice == "2":

            print("\n===== All Student Records =====")
            manager.view_students()

        elif choice == "3":

            print("\n===== Search Student =====")

            search_term = input(
                "Enter Student ID or Name: "
            ).strip()

            if search_term:
                manager.search_student(search_term)
                print("Search field cannot be empty.")

        elif choice == "4":

            print("\n===== Update Student =====")

            student_id = input(
                "Enter Student ID to Update: "
            ).strip()

            if student_id:
                manager.update_student(student_id)
                manager.save_to_file()
            else:
                print("Student ID cannot be empty.")

        elif choice == "5":

            print("\n===== Delete Student =====")

            student_id = input(
                "Enter Student ID to Delete: "
            ).strip()

            if student_id:
                manager.delete_student(student_id)
                manager.save_to_file()
            else:
                print("Student ID cannot be empty.")

        
        elif choice == "6":

            manager.sort_students_by_marks()

        elif choice == "7":

            manager.calculate_average_marks()

        elif choice == "8":

            manager.display_top_student()

        elif choice == "9":

            manager.sort_students_by_name()

        elif choice == "10":

            print("\nThank you for using Student Management System!")
            print("Program closed successfully.")
            break

        else:

            print("\n Invalid choice! Please select between 1 and 10.")



if __name__ == "__main__":
    main()
