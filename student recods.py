# ==========================================
# Student File Management System
# ==========================================

FILE_NAME = "students.txt"


# ==========================================
# 1. Create students.txt and write
#    at least five student records
# ==========================================

def create_file():
    students = [
        "S001,Ali,20\n",
        "S002,Sara,21\n",
        "S003,Ahmad,19\n",
        "S004,Fatima,22\n",
        "S005,Omar,20\n"
    ]

    with open(FILE_NAME, "w") as file:
        file.writelines(students)

    print("students.txt created successfully.")


# ==========================================
# 2. Read and display all records
# ==========================================

def display_records():
    try:
        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        print("\n===== ALL STUDENT RECORDS =====")

        for record in records:
            record = record.strip()

            if record:
                student_id, name, age = record.split(",")
                print(
                    f"ID: {student_id}, "
                    f"Name: {name}, "
                    f"Age: {age}"
                )

    except FileNotFoundError:
        print("Error: students.txt does not exist.")


# ==========================================
# 3. Search for a student by ID
# ==========================================

def search_student(student_id):
    try:
        with open(FILE_NAME, "r") as file:

            for record in file:
                record = record.strip()

                if not record:
                    continue

                student_data = record.split(",")

                if student_data[0] == student_id:
                    print("\n===== STUDENT FOUND =====")
                    print("ID:", student_data[0])
                    print("Name:", student_data[1])
                    print("Age:", student_data[2])
                    return

        print(f"\nStudent with ID {student_id} not found.")

    except FileNotFoundError:
        print("Error: students.txt does not exist.")


# ==========================================
# 4. Append a new student
# ==========================================

def append_student(student_id, name, age):
    try:
        with open(FILE_NAME, "a") as file:
            file.write(f"{student_id},{name},{age}\n")

        print(
            f"\nStudent {name} added successfully."
        )

    except FileNotFoundError:
        print("Error: students.txt does not exist.")


# ==========================================
# 5. Count total records
# ==========================================

def count_records():
    try:
        with open(FILE_NAME, "r") as file:
            count = sum(
                1 for record in file
                if record.strip()
            )

        print("\n===== TOTAL RECORDS =====")
        print("Total students:", count)

    except FileNotFoundError:
        print("Error: students.txt does not exist.")


# ==========================================
# MAIN PROGRAM
# ==========================================

# Create the file with five students
create_file()

# Read and display all records
display_records()

# Search for a student by ID
search_student("S003")

# Search for a student that does not exist
search_student("S999")

# Append a new student
append_student("S006", "Maryam", 21)

# Display records again
display_records()

# Count total records
count_records()
