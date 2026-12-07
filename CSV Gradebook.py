import csv


# ============================================================
# File names
# ============================================================

INPUT_FILE = "students.csv"
OUTPUT_FILE = "results.csv"

# Passing threshold
PASS_THRESHOLD = 60


# ============================================================
# 1. Create the CSV file
# ============================================================

def create_students_csv() -> None:
    students = [
        {
            "student_id": "S001",
            "name": "Ali Ahmad",
            "midterm": 70,
            "final": 80
        },
        {
            "student_id": "S002",
            "name": "Sara Khan",
            "midterm": 85,
            "final": 90
        },
        {
            "student_id": "S003",
            "name": "John, Smith",
            "midterm": 55,
            "final": 50
        },
        {
            "student_id": "S004",
            "name": "Mary Jane",
            "midterm": 60,
            "final": 65
        },
        {
            "student_id": "S005",
            "name": "O'Brien, Patrick",
            "midterm": 90,
            "final": 95
        },
        {
            "student_id": "S006",
            "name": "Fatima Zahra",
            "midterm": 45,
            "final": 55
        }
    ]

    fieldnames = [
        "student_id",
        "name",
        "midterm",
        "final"
    ]

    with open(
        INPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(students)


# ============================================================
# 2. Read records using csv.DictReader
# ============================================================

def calculate_results() -> list[dict[str, object]]:
    results: list[dict[str, object]] = []

    with open(
        INPUT_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            midterm = float(row["midterm"])
            final = float(row["final"])

            # Calculate total and average
            total = midterm + final
            average = total / 2

            result = {
                "student_id": row["student_id"],
                "name": row["name"],
                "midterm": midterm,
                "final": final,
                "total": total,
                "average": average
            }

            results.append(result)

    return results


# ============================================================
# 3. Display all students
# ============================================================

def display_results(
    results: list[dict[str, object]]
) -> None:

    print("===== STUDENT RESULTS =====")

    for student in results:
        print(
            f"ID: {student['student_id']}, "
            f"Name: {student['name']}, "
            f"Midterm: {student['midterm']}, "
            f"Final: {student['final']}, "
            f"Total: {student['total']}, "
            f"Average: {student['average']:.2f}"
        )


# ============================================================
# 4. Display students who passed
# ============================================================

def display_passed_students(
    results: list[dict[str, object]],
    threshold: float
) -> None:

    print(
        f"\n===== STUDENTS WITH AVERAGE >= "
        f"{threshold} ====="
    )

    passed_students = [
        student
        for student in results
        if student["average"] >= threshold
    ]

    for student in passed_students:
        print(
            f"{student['student_id']} - "
            f"{student['name']} - "
            f"Average: {student['average']:.2f}"
        )


# ============================================================
# 5. Write calculated results to results.csv
# ============================================================

def write_results_csv(
    results: list[dict[str, object]]
) -> None:

    fieldnames = [
        "student_id",
        "name",
        "midterm",
        "final",
        "total",
        "average"
    ]

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for student in results:
            writer.writerow(student)


# ============================================================
# Main Program
# ============================================================

# Create students.csv
create_students_csv()

# Read CSV and calculate results
results = calculate_results()

# Display all calculated results
display_results(results)

# Display students who passed
display_passed_students(
    results,
    PASS_THRESHOLD
)

# Write calculated results to results.csv
write_results_csv(results)

print("\nresults.csv created successfully.")
