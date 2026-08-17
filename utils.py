from student import InvalidStudentDataError


def get_marks(prompt="Enter marks (0-100): "):
    while True:
        try:
            marks = float(input(prompt))
            if not 0 <= marks <= 100:
                raise InvalidStudentDataError("Marks must be between 0 and 100.")
            return marks
        except ValueError:
            print("Please enter a valid number.")
        except InvalidStudentDataError as error:
            print(error)


def display_student(student):
    print(
        f"Roll No: {student.roll_no} | "
        f"Name: {student.name} | "
        f"Course: {student.course} | "
        f"Marks: {student.marks:g}"
    )
