"""Student Management System - command-line Python project."""

from student_manager import StudentManager


def read_grade(prompt: str) -> float:
    """Read a grade between 0 and 100."""
    while True:
        try:
            grade = float(input(prompt))
            if 0 <= grade <= 100:
                return grade
            print("Grade must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    manager = StudentManager()

    while True:
        print("\n=== Student Management System ===")
        print("1. Add student")
        print("2. List students")
        print("3. Search student")
        print("4. Update student grades")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            student_id = input("Student ID: ").strip()
            name = input("Student name: ").strip()
            if not student_id or not name:
                print("ID and name cannot be empty.")
                continue
            grades = []
            count_text = input("How many grades do you want to add? ").strip()
            try:
                count = int(count_text)
                if count < 0:
                    raise ValueError
            except ValueError:
                print("Enter a non-negative whole number.")
                continue
            for index in range(count):
                grades.append(read_grade(f"Grade {index + 1} (0-100): "))
            try:
                manager.add_student(student_id, name, grades)
                print("Student added successfully.")
            except ValueError as error:
                print(error)

        elif choice == "2":
            students = manager.list_students()
            if not students:
                print("No students have been added yet.")
            for student in students:
                print(student)

        elif choice == "3":
            student_id = input("Enter student ID: ").strip()
            student = manager.find_student(student_id)
            print(student if student else "Student not found.")

        elif choice == "4":
            student_id = input("Enter student ID: ").strip()
            student = manager.find_student(student_id)
            if not student:
                print("Student not found.")
                continue
            grades = []
            count_text = input("How many grades should be saved? ").strip()
            try:
                count = int(count_text)
                if count < 0:
                    raise ValueError
            except ValueError:
                print("Enter a non-negative whole number.")
                continue
            for index in range(count):
                grades.append(read_grade(f"Grade {index + 1} (0-100): "))
            manager.update_grades(student_id, grades)
            print("Grades updated.")

        elif choice == "5":
            student_id = input("Enter student ID: ").strip()
            if manager.delete_student(student_id):
                print("Student deleted.")
            else:
                print("Student not found.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please choose from 1 to 6.")


if __name__ == "__main__":
    main()
