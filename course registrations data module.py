from typing import Dict, Set


# ==========================================
# Student Course Registration System
# ==========================================

# Dictionary keyed by Student ID
# Each student record contains:
# - name
# - set of registered course codes
students: Dict[str, Dict[str, object]] = {
    "S001": {
        "name": "Ali",
        "courses": {"CS101", "MATH101", "ENG101"}
    },
    "S002": {
        "name": "Sara",
        "courses": {"CS101", "PHY101", "MATH101"}
    },
    "S003": {
        "name": "Ahmad",
        "courses": {"CS101", "ENG101"}
    }
}


# ==========================================
# Add a course
# ==========================================

def add_course(
    students: Dict[str, Dict[str, object]],
    student_id: str,
    course_code: str
) -> None:

    if student_id not in students:
        print("Student not found.")
        return

    courses: Set[str] = students[student_id]["courses"]  # type: ignore

    # Set automatically prevents duplicates
    if course_code in courses:
        print(
            f"{course_code} is already registered "
            f"for {students[student_id]['name']}."
        )
    else:
        courses.add(course_code)
        print(
            f"{course_code} added successfully "
            f"for {students[student_id]['name']}."
        )


# ==========================================
# Drop a course
# ==========================================

def drop_course(
    students: Dict[str, Dict[str, object]],
    student_id: str,
    course_code: str
) -> None:

    if student_id not in students:
        print("Student not found.")
        return

    courses: Set[str] = students[student_id]["courses"]  # type: ignore

    if course_code in courses:
        courses.remove(course_code)
        print(
            f"{course_code} dropped successfully "
            f"for {students[student_id]['name']}."
        )
    else:
        print(
            f"{course_code} is not registered "
            f"for {students[student_id]['name']}."
        )


# ==========================================
# Find common courses
# Set Intersection
# ==========================================

def common_courses(
    students: Dict[str, Dict[str, object]],
    student_id1: str,
    student_id2: str
) -> Set[str]:

    courses1: Set[str] = students[student_id1]["courses"]  # type: ignore
    courses2: Set[str] = students[student_id2]["courses"]  # type: ignore

    return courses1.intersection(courses2)


# ==========================================
# Find all unique courses
# Set Union
# ==========================================

def all_unique_courses(
    students: Dict[str, Dict[str, object]]
) -> Set[str]:

    all_courses: Set[str] = set()

    for student in students.values():
        courses: Set[str] = student["courses"]  # type: ignore
        all_courses = all_courses.union(courses)

    return all_courses


# ==========================================
# Display students
# ==========================================

def display_students(
    students: Dict[str, Dict[str, object]]
) -> None:

    for student_id, record in students.items():
        print(
            f"{student_id}: {record['name']} "
            f"-> {sorted(record['courses'])}"
        )


# ==========================================
# Demonstration
# ==========================================

print("===== INITIAL STUDENTS =====")
display_students(students)


# Add a new course
print("\n===== ADD COURSE =====")
add_course(students, "S001", "PHY101")


# Try adding a duplicate course
print("\n===== ADD DUPLICATE COURSE =====")
add_course(students, "S001", "CS101")


# Drop a course
print("\n===== DROP COURSE =====")
drop_course(students, "S001", "ENG101")


# Try dropping a course that doesn't exist
print("\n===== DROP NON-REGISTERED COURSE =====")
drop_course(students, "S001", "HIST101")


# Display updated records
print("\n===== UPDATED STUDENTS =====")
display_students(students)


# Find common courses
print("\n===== COMMON COURSES =====")

common = common_courses(students, "S001", "S002")

print(
    f"Common courses between "
    f"{students['S001']['name']} and "
    f"{students['S002']['name']}:"
)

print(sorted(common))


# Find all unique courses
print("\n===== ALL UNIQUE COURSES =====")

unique_courses = all_unique_courses(students)

print("All courses offered/registered:")
print(sorted(unique_courses))
