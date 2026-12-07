import json
import re
from pathlib import Path
from typing import Any


# ============================================================
# FILE PATHS
# ============================================================

DATA_FILE = Path("students.json")
BACKUP_FILE = Path("students_backup.json")


# ============================================================
# DEFAULT DATA
# ============================================================

DEFAULT_STUDENTS: list[dict[str, Any]] = [
    {
        "student_id": "S001",
        "name": "Ali Ahmad",
        "department": "Computer Science",
        "semester": 3
    },
    {
        "student_id": "S002",
        "name": "Sara Khan",
        "department": "Information Technology",
        "semester": 2
    },
    {
        "student_id": "S003",
        "name": "Ahmad Rahimi",
        "department": "Software Engineering",
        "semester": 4
    }
]


# ============================================================
# VALIDATION FUNCTIONS
# ============================================================

def validate_student_id(student_id: str) -> bool:
    """
    Student ID must follow the format:
    S001, S002, S003, etc.
    """

    pattern = r"^S\d{3,}$"

    return bool(re.fullmatch(pattern, student_id.strip()))


def validate_student(
    student_id: str,
    name: str,
    department: str,
    semester: int
) -> None:
    """
    Validate all required student fields.
    Raises ValueError if any field is invalid.
    """

    if not student_id.strip():
        raise ValueError("Student ID is required.")

    if not validate_student_id(student_id):
        raise ValueError(
            "Student ID must look like S001, S002, etc."
        )

    if not name.strip():
        raise ValueError("Student name is required.")

    if not department.strip():
        raise ValueError("Department is required.")

    if semester < 1:
        raise ValueError(
            "Semester must be greater than or equal to 1."
        )


# ============================================================
# LOAD STUDENTS
# ============================================================

def load_students() -> list[dict[str, Any]]:
    """
    Load students from students.json.

    If the file does not exist, create it with
    default student records.

    If the JSON is corrupted, report the error and
    return an empty list.
    """

    if not DATA_FILE.exists():
        print("students.json does not exist.")
        print("Creating sample data...")

        save_students(DEFAULT_STUDENTS)

        return DEFAULT_STUDENTS.copy()

    try:
        with DATA_FILE.open(
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(
                "Student data must be a list."
            )

        return data

    except json.JSONDecodeError:
        print(
            "Error: students.json is corrupted "
            "or contains invalid JSON."
        )

        print(
            "The program will start with an empty "
            "student list."
        )

        return []

    except OSError as error:
        print(f"File error: {error}")
        return []


# ============================================================
# SAVE STUDENTS
# ============================================================

def save_students(
    students: list[dict[str, Any]]
) -> None:
    """
    Save student records to students.json.
    """

    try:
        with DATA_FILE.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                students,
                file,
                indent=4
            )

    except OSError as error:
        print(f"Could not save students: {error}")


# ============================================================
# CREATE BACKUP
# ============================================================

def create_backup() -> bool:
    """
    Create a backup before update/delete operations.
    """

    if not DATA_FILE.exists():
        return True

    try:
        # Read the current file
        with DATA_FILE.open(
            "r",
            encoding="utf-8"
        ) as source:

            data = source.read()

        # Write backup
        with BACKUP_FILE.open(
            "w",
            encoding="utf-8"
        ) as backup:

            backup.write(data)

        print(
            f"Backup created: {BACKUP_FILE}"
        )

        return True

    except OSError as error:
        print(f"Backup failed: {error}")
        return False


# ============================================================
# ADD STUDENT
# ============================================================

def add_student(
    students: list[dict[str, Any]],
    student_id: str,
    name: str,
    department: str,
    semester: int
) -> bool:

    try:
        validate_student(
            student_id,
            name,
            department,
            semester
        )
    except ValueError as error:
        print(f"Validation error: {error}")
        return False

    # Check duplicate ID
    for student in students:
        if student["student_id"] == student_id:
            print(
                f"Student ID {student_id} already exists."
            )
            return False

    new_student = {
        "student_id": student_id.strip(),
        "name": name.strip(),
        "department": department.strip(),
        "semester": semester
    }

    students.append(new_student)

    save_students(students)

    print(
        f"Student {name} added successfully."
    )

    return True


# ============================================================
# LIST STUDENTS
# ============================================================

def list_students(
    students: list[dict[str, Any]]
) -> None:

    print("\n========== STUDENT LIST ==========")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print(
            f"ID: {student['student_id']} | "
            f"Name: {student['name']} | "
            f"Department: {student['department']} | "
            f"Semester: {student['semester']}"
        )


# ============================================================
# SEARCH STUDENT
# ============================================================

def search_student(
    students: list[dict[str, Any]],
    student_id: str
) -> dict[str, Any] | None:

    for student in students:
        if student["student_id"] == student_id:
            return student

    return None


def display_search_result(
    students: list[dict[str, Any]],
    student_id: str
) -> None:

    student = search_student(
        students,
        student_id
    )

    if student is None:
        print(
            f"Student {student_id} was not found."
        )
        return

    print("\n========== STUDENT FOUND ==========")

    print("Student ID:", student["student_id"])
    print("Name:", student["name"])
    print("Department:", student["department"])
    print("Semester:", student["semester"])


# ============================================================
# UPDATE STUDENT
# ============================================================

def update_student(
    students: list[dict[str, Any]],
    student_id: str,
    new_name: str,
    new_department: str,
    new_semester: int
) -> bool:

    student = search_student(
        students,
        student_id
    )

    if student is None:
        print(
            f"Student {student_id} was not found."
        )
        return False

    try:
        validate_student(
            student_id,
            new_name,
            new_department,
            new_semester
        )
    except ValueError as error:
        print(f"Validation error: {error}")
        return False

    # Backup BEFORE destructive replacement
    if not create_backup():
        print("Update cancelled because backup failed.")
        return False

    student["name"] = new_name.strip()
    student["department"] = new_department.strip()
    student["semester"] = new_semester

    save_students(students)

    print(
        f"Student {student_id} updated successfully."
    )

    return True


# ============================================================
# DELETE STUDENT
# ============================================================

def delete_student(
    students: list[dict[str, Any]],
    student_id: str
) -> bool:

    student = search_student(
        students,
        student_id
    )

    if student is None:
        print(
            f"Student {student_id} was not found."
        )
        return False

    # Backup BEFORE deletion
    if not create_backup():
        print("Delete cancelled because backup failed.")
        return False

    students.remove(student)

    save_students(students)

    print(
        f"Student {student_id} deleted successfully."
    )

    return True


# ============================================================
# DEMONSTRATION
# ============================================================

def main() -> None:

    print("========================================")
    print(" FILE-BASED STUDENT MANAGEMENT SYSTEM")
    print("========================================")

    # Load data when program starts
    students = load_students()

    # ----------------------------------------
    # LIST
    # ----------------------------------------

    list_students(students)

    # ----------------------------------------
    # ADD
    # ----------------------------------------

    print("\n========== ADD STUDENT ==========")

    add_student(
        students,
        "S004",
        "Fatima Zahra",
        "Computer Science",
        2
    )

    # ----------------------------------------
    # SEARCH
    # ----------------------------------------

    print("\n========== SEARCH ==========")

    display_search_result(
        students,
        "S004"
    )

    # ----------------------------------------
    # UPDATE
    # ----------------------------------------

    print("\n========== UPDATE ==========")

    update_student(
        students,
        "S004",
        "Fatima Zahra",
        "Software Engineering",
        3
    )

    # ----------------------------------------
    # LIST AFTER UPDATE
    # ----------------------------------------

    list_students(students)

    # ----------------------------------------
    # DELETE
    # ----------------------------------------

    print("\n========== DELETE ==========")

    delete_student(
        students,
        "S004"
    )

    # ----------------------------------------
    # FINAL LIST
    # ----------------------------------------

    list_students(students)


# ============================================================
# RUN PROGRAM
# ============================================================

if __name__ == "__main__":
    main()
