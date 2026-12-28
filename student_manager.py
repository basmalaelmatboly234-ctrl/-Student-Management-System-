"""Student operations and JSON file storage."""

import json
from pathlib import Path

from student import Student


class StudentManager:
    """Manage students and persist them in a JSON file."""

    def __init__(self, data_file: str = "students.json"):
        self.data_file = Path(data_file)
        self.students: dict[str, Student] = {}
        self.load()

    def add_student(self, student_id: str, name: str, grades: list[float] | None = None) -> None:
        if student_id in self.students:
            raise ValueError("A student with this ID already exists.")
        if not student_id.strip() or not name.strip():
            raise ValueError("Student ID and name are required.")
        student = Student(student_id.strip(), name.strip())
        for grade in grades or []:
            student.add_grade(grade)
        self.students[student.student_id] = student
        self.save()

    def list_students(self) -> list[Student]:
        return sorted(self.students.values(), key=lambda item: item.student_id)

    def find_student(self, student_id: str) -> Student | None:
        return self.students.get(student_id)

    def update_grades(self, student_id: str, grades: list[float]) -> bool:
        student = self.find_student(student_id)
        if student is None:
            return False
        # Validate all grades before replacing the existing list.
        if any(not 0 <= grade <= 100 for grade in grades):
            raise ValueError("Every grade must be between 0 and 100.")
        student.grades = [float(grade) for grade in grades]
        self.save()
        return True

    def delete_student(self, student_id: str) -> bool:
        if student_id not in self.students:
            return False
        del self.students[student_id]
        self.save()
        return True

    def save(self) -> None:
        data = [student.to_dict() for student in self.list_students()]
        self.data_file.write_text(json.dumps(data, indent=4), encoding="utf-8")

    def load(self) -> None:
        if not self.data_file.exists():
            return
        try:
            data = json.loads(self.data_file.read_text(encoding="utf-8"))
            self.students = {
                item["student_id"]: Student.from_dict(item)
                for item in data
            }
        except (json.JSONDecodeError, KeyError, TypeError) as error:
            raise ValueError(f"Could not read student data from {self.data_file}") from error
