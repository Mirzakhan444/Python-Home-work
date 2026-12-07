# Create students.txt and write at least five student records

students = [
    "101,Ali,20\n",
    "102,Ahmad,21\n",
    "103,Sara,19\n",
    "104,Zainab,22\n",
    "105,Omar,20\n"
]

try:
    with open("students.txt", "w") as file:
        file.writelines(students)
except Exception as e:
    print("Error while creating the file:", e)


# Read and display all records
try:
    with open("students.txt", "r") as file:
        records = file.readlines()

    print("All Student Records:")
    for record in records:
        print(record.strip())

except FileNotFoundError:
    print("students.txt does not exist.")


# Search for a student by ID
search_id = input("\nEnter student ID to search: ")

try:
    with open("students.txt", "r") as file:
        found = False

        for record in file:
            student_id, name, age = record.strip().split(",")

            if student_id == search_id:
                print("Student found:")
                print("ID:", student_id)
                print("Name:", name)
                print("Age:", age)
                found = True
                break

        if not found:
            print("Student with ID", search_id, "not found.")

except FileNotFoundError:
    print("students.txt does not exist.")


# Append a new student
new_student = "106,Fatima,21\n"

try:
    with open("students.txt", "a") as file:
        file.write(new_student)

    print("\nNew student added successfully.")

except FileNotFoundError:
    print("students.txt does not exist.")


# Count total records
try:
    with open("students.txt", "r") as file:
        total_records = sum(1 for line in file if line.strip())

    print("Total number of records:", total_records)

except FileNotFoundError:
    print("students.txt does not exist.")
