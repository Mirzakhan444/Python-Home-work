# ==========================================
# Grade Validation Program
# ==========================================


# ==========================================
# Custom Exception
# ==========================================

class InvalidGradeError(Exception):
    """Raised when a grade is invalid."""
    pass


# ==========================================
# Validation Logic
# ==========================================

def validate_grade(value: str) -> float:
    """
    Convert the input to a number and validate
    that the grade is between 0 and 100.

    Returns:
        float: Valid grade

    Raises:
        InvalidGradeError: If the grade is not numeric
                           or is outside 0-100.
    """

    # Safely convert input to numeric form
    try:
        grade = float(value)

    except (ValueError, TypeError):
        raise InvalidGradeError(
            "Grade must be a numeric value."
        )

    # Check grade range
    if grade < 0 or grade > 100:
        raise InvalidGradeError(
            "Grade must be between 0 and 100."
        )

    return grade


# ==========================================
# User Interface Logic
# ==========================================

def test_grade(value: str) -> None:
    """
    Test a grade and display a user-friendly message.
    """

    try:
        grade = validate_grade(value)

        print(
            f"'{value}' is valid. "
            f"Grade = {grade}"
        )

    except InvalidGradeError as error:
        print(
            f"'{value}' is invalid: {error}"
        )


# ==========================================
# Test Cases
# ==========================================

print("===== GRADE VALIDATION TESTS =====")

# 1. Valid grade
test_grade("85")

# 2. Non-numeric value
test_grade("abc")

# 3. Negative value
test_grade("-10")

# 4. Grade greater than 100
test_grade("120")

# Additional valid boundary tests
test_grade("0")
test_grade("100")


# ==========================================
# User Input Example
# ==========================================

print("\n===== USER INPUT =====")

user_value = input(
    "Enter a grade between 0 and 100: "
)

test_grade(user_value)
