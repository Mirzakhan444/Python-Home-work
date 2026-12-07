from abc import ABC, abstractmethod


# Abstract base class
class Person(ABC):
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        # Simple email validation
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
        return f"Student - {self.name}, Email: {self.email}, ID: {self.student_id}"


# Lecturer subclass
class Lecturer(Person):
    def __init__(self, name, email, employee_id):
        super().__init__(name, email)
        self.employee_id = employee_id

    def role_info(self):
        return f"Employee ID: {self.employee_id}"

    def __str__(self):
        return f"Lecturer - {self.name}, Email: {self.email}, ID: {self.employee_id}"


# Course class using composition
class Course:
    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.students = []

    def add_student(self, student):
        if isinstance(student, Student):
            self.students.append(student)
        else:
            raise TypeError("Only Student objects can be added.")

    def __str__(self):
        student_list = "\n".join(
            f"  - {student.name} ({student.student_id})"
            for student in self.students
        )

        return (
            f"Course: {self.course_name}\n"
            f"Course Code: {self.course_code}\n"
            f"Students:\n{student_list}"
        )


# -----------------------------
# Creating objects
# -----------------------------

student1 = Student("Ali", "ali@gmail.com", "S001")
student2 = Student("Ahmad", "ahmad@gmail.com", "S002")

lecturer1 = Lecturer("Dr. Sara", "sara@university.edu", "L001")


# Course contains Student objects
course = Course("Object Oriented Programming", "CS101")
course.add_student(student1)
course.add_student(student2)


# -----------------------------
# Polymorphism
# -----------------------------

people = [student1, student2, lecturer1]

for person in people:
    print(person)
    print(person.role_info())
    print("-" * 40)


# Print course information
print(course)
