class InvalidStudentDataError(Exception):
    """Raised when student data is invalid."""


class Student:
    def __init__(self, roll_no, name, course, marks):
        self.roll_no = str(roll_no).strip()
        self.name = str(name).strip()
        self.course = str(course).strip()
        self.marks = float(marks)
        self.validate()

    def validate(self):
        if not self.roll_no:
            raise InvalidStudentDataError("Roll number is required.")
        if not self.name:
            raise InvalidStudentDataError("Name is required.")
        if not self.course:
            raise InvalidStudentDataError("Course is required.")
        if not 0 <= self.marks <= 100:
            raise InvalidStudentDataError("Marks must be between 0 and 100.")

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "course": self.course,
            "marks": f"{self.marks:g}"
        }

    @classmethod
    def from_dict(cls, row):
        return cls(row["roll_no"], row["name"], row["course"], row["marks"])
