# ==========================================
# Student Scores Management Program
# ==========================================

# 1. Create a list of at least 10 student scores
scores = [75, 88, 55, 92, 60, 45, 88, 70, 95, 52, 67, 88]

print("Original Scores:")
print(scores)


# 2. Calculate minimum, maximum and average
minimum_score = min(scores)
maximum_score = max(scores)
average_score = sum(scores) / len(scores)

print("\nScore Statistics:")
print("Minimum:", minimum_score)
print("Maximum:", maximum_score)
print("Average:", round(average_score, 2))


# 3. Create a new list containing scores >= 60
# Using list comprehension
passing_scores = [score for score in scores if score >= 60]

print("\nScores >= 60:")
print(passing_scores)


# 4. Convert the list to a set
score_set = set(scores)

print("\nScores as a Set:")
print(score_set)

print("\nExplanation:")
print("The set removes duplicate values.")
print("For example, 88 appears multiple times in the list,")
print("but it appears only once in the set.")


# 5. Create a dictionary mapping student IDs to names
students = {
    "S001": "Ali",
    "S002": "Ahmad",
    "S003": "Sara",
    "S004": "Fatima",
    "S005": "Omar",
    "S006": "Maryam",
    "S007": "Hamid",
    "S008": "Zainab",
    "S009": "Bilal",
    "S010": "Aisha",
    "S011": "Karim",
    "S012": "Laila"
}

print("\nStudent Dictionary:")
print(students)


# 6. Search for one student by ID
search_id = "S005"

if search_id in students:
    print("\nStudent Search:")
    print("ID:", search_id)
    print("Name:", students[search_id])
else:
    print("\nStudent not found.")


# 7. Create student records
student_records = [
    ("S001", "Ali", 75),
    ("S002", "Ahmad", 88),
    ("S003", "Sara", 55),
    ("S004", "Fatima", 92),
    ("S005", "Omar", 60),
    ("S006", "Maryam", 45),
    ("S007", "Hamid", 88),
    ("S008", "Zainab", 70),
    ("S009", "Bilal", 95),
    ("S010", "Aisha", 52),
    ("S011", "Karim", 67),
    ("S012", "Laila", 88)
]


# 8. Sort student records by score
sorted_records = sorted(
    student_records,
    key=lambda student: student[2]
)

print("\nStudents Sorted by Score:")
for student in sorted_records:
    print(student)


# 9. Use enumerate()
print("\nStudent List Using enumerate():")

for number, record in enumerate(student_records, start=1):
    print(number, record[1], "-", record[2])


# 10. Use zip()
names = ["Ali", "Ahmad", "Sara", "Fatima", "Omar"]
scores2 = [75, 88, 55, 92, 60]

print("\nNames and Scores Using zip():")

for name, score in zip(names, scores2):
    print(name, ":", score)
