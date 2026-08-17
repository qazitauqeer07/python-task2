import csv
from pathlib import Path
from student import Student, InvalidStudentDataError

DATA_FILE = Path("students.csv")


class StudentManager:
    FIELDS = ["roll_no", "name", "course", "marks"]

    def __init__(self, filename=DATA_FILE):
        self.filename = Path(filename)
        self.students = []
        self.load()

    def load(self):
        self.students.clear()
        if not self.filename.exists():
            return
        try:
            with self.filename.open("r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        self.students.append(Student.from_dict(row))
                    except (KeyError, ValueError, InvalidStudentDataError):
                        continue
        except OSError as error:
            print(f"File read error: {error}")

    def save(self):
        try:
            with self.filename.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=self.FIELDS)
                writer.writeheader()
                for student in self.students:
                    writer.writerow(student.to_dict())
        except OSError as error:
            print(f"File write error: {error}")

    def find(self, roll_no):
        roll_no = str(roll_no).strip()
        for student in self.students:
            if student.roll_no == roll_no:
                return student
        return None

    def add(self, student):
        if self.find(student.roll_no):
            raise InvalidStudentDataError("Roll number already exists.")
        self.students.append(student)
        self.save()

    def update(self, roll_no, name, course, marks):
        student = self.find(roll_no)
        if not student:
            return False
        updated = Student(roll_no, name, course, marks)
        student.name = updated.name
        student.course = updated.course
        student.marks = updated.marks
        self.save()
        return True

    def delete(self, roll_no):
        student = self.find(roll_no)
        if not student:
            return False
        self.students.remove(student)
        self.save()
        return True
