
def get_valid_age():
    while True:
        try:
            age = int(input("Enter Student Age: "))

            if age > 0:
                return age

            print("Age must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")


def get_valid_marks():
    while True:
        try:
            marks = float(input("Enter Student Marks (0-100): "))

            if 0 <= marks <= 100:
                return marks

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter valid numeric marks.")
