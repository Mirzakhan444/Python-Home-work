from abc import ABC, abstractmethod


# Abstract base class
class Person(ABC):
    def __init__(self, name, email):
        self.name = name
        self.email = email

    # Property for email validation
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address")
        self._email = value

    @abstractmethod
    def role_info(self):
        pass

    def __str__(self):
        return f"Name: {self.name}, Email: {self.email}"


# Student subclass
class Student(Person):
    def __init__(self, name, email, student_id):
        super().__init__(name, email)
        self.student_id = student_id

    def role_info(self):
        return f"Student ID: {self.student_id}"

    def __str__(self):
        return f"{super().__str__()}, Student ID: {self.student_id}"


# Lecturer subclass
class Lecturer(Person):
    def __init__(self, name, email, employee_id, subject):
        super().__init__(name, email)
        self.employee_id = employee_id
        self.subject = subject

    def role_info(self):
        return f"Lecturer, Subject: {self.subject}"

    def __str__(self):
        return (
            f"{super().__str__()}, "
            f"Employee ID: {self.employee_id}, "
            f"Subject: {self.subject}"
        )


# Course class using composition
class Course:
    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.students = []  # Course contains Student objects

    def add_student(self, student):
        if isinstance(student, Student):
            self.students.append(student)
        else:
            raise TypeError("Only Student objects can be added.")

    def __str__(self):
        result = f"\nCourse: {self.course_name} ({self.course_code})"
        result += "\nStudents:"

        if not self.students:
            result += "\nNo students enrolled."
        else:
            for student in self.students:
                result += f"\n- {student.name} ({student.student_id})"

        return result


# -------------------------
# Creating objects
# -------------------------

student1 = Student(
    "Ali Ahmad",
    "ali@gmail.com",
    "S001"
)

student2 = Student(
    "Sara Khan",
    "sara@gmail.com",
    "S002"
)

lecturer1 = Lecturer(
    "Dr. John Smith",
    "john@university.com",
    "L001",
    "Object Oriented Programming"
)


# -------------------------
# Polymorphism
# -------------------------

people = [student1, student2, lecturer1]

print("=== PEOPLE INFORMATION ===")

for person in people:
    print(person)
    print(person.role_info())
    print()


# -------------------------
# Composition
# -------------------------

course = Course(
    "Object Oriented Programming",
    "CS101"
)

course.add_student(student1)
course.add_student(student2)

print(course)
