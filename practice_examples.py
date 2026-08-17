import json

# Lists
students = ["Aman", "Riya", "Kabir"]

# Tuple
student_info = ("101", "Aman", "Computer Engineering")

# Set
courses = {"CSE", "IT", "CSE"}

# Dictionary
student = {"roll_no": "101", "name": "Aman", "marks": 82}

# Nested collection
records = [
    {"roll_no": "101", "name": "Aman", "marks": 82},
    {"roll_no": "102", "name": "Riya", "marks": 91},
]

# List comprehension
high_scorers = [r["name"] for r in records if r["marks"] >= 85]

# String operations
text = "Student Record Management"
print(text.upper())
print(text.lower())
print(text[:7])
print("Record" in text)
print(f"Total records: {len(records)}")

# Text file handling
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Task 2 demonstrates Python file handling.")

# JSON basics
with open("config.json", "w", encoding="utf-8") as file:
    json.dump({"project": "Student Record Management System"}, file, indent=2)

print("High scorers:", high_scorers)
