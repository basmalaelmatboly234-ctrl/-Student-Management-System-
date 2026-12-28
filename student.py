"""Student model."""


class Student:
    """Represent one student and their grades."""

    def __init__(self, student_id: str, name: str, grades: list[float] | None = None):
        self.student_id = student_id
        self.name = name
        self.grades = grades if grades is not None else []

    def add_grade(self, grade: float) -> None:
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.grades.append(float(grade))

    def average(self) -> float | None:
        """Return the average, or None when there are no grades."""
        if not self.grades:
            return None
        return sum(self.grades) / len(self.grades)

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grades": self.grades,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(data["student_id"], data["name"], data.get("grades", []))

    def __str__(self) -> str:
        avg = self.average()
        average_text = f"{avg:.2f}" if avg is not None else "N/A"
        return (
            f"ID: {self.student_id} | Name: {self.name} | "
            f"Grades: {self.grades} | Average: {average_text}"
        )
