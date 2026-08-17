from manager import StudentManager
from student import Student, InvalidStudentDataError
from utils import get_marks, display_student


def add_student(manager):
    try:
        roll_no = input("Enter roll number: ")
        name = input("Enter student name: ")
        course = input("Enter course: ")
        marks = get_marks()

        manager.add(Student(roll_no, name, course, marks))
        print("Student added successfully.")
    except InvalidStudentDataError as error:
        print(f"Error: {error}")


def view_students(manager):
    if not manager.students:
        print("No student records found.")
        return

    print("\n--- All Student Records ---")
    for student in manager.students:
        display_student(student)


def search_student(manager):
    roll_no = input("Enter roll number to search: ")
    student = manager.find(roll_no)

    if student:
        display_student(student)
    else:
        print("Student not found.")


def update_student(manager):
    roll_no = input("Enter roll number to update: ")
    student = manager.find(roll_no)

    if not student:
        print("Student not found.")
        return

    try:
        name = input(f"Name [{student.name}]: ").strip() or student.name
        course = input(f"Course [{student.course}]: ").strip() or student.course
        marks_text = input(f"Marks [{student.marks:g}]: ").strip()
        marks = student.marks if not marks_text else float(marks_text)

        if manager.update(roll_no, name, course, marks):
            print("Student updated successfully.")
    except (ValueError, InvalidStudentDataError) as error:
        print(f"Error: {error}")


def delete_student(manager):
    roll_no = input("Enter roll number to delete: ")

    if manager.delete(roll_no):
        print("Student deleted successfully.")
    else:
        print("Student not found.")


def main():
    manager = StudentManager()

    while True:
        print("""
====================================================
       STUDENT RECORD MANAGEMENT SYSTEM
====================================================
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
====================================================
""")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(manager)
        elif choice == "2":
            view_students(manager)
        elif choice == "3":
            search_student(manager)
        elif choice == "4":
            update_student(manager)
        elif choice == "5":
            delete_student(manager)
        elif choice == "6":
            print("Thank you for using the application.")
            break
        else:
            print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()
