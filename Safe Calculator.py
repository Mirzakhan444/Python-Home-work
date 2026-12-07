# ==========================================
# Calculator with Exception Handling
# ==========================================


# Custom exception for unsupported operations
class InvalidOperationError(Exception):
    pass


# ==========================================
# Perform calculation
# ==========================================

def calculate(num1: float, num2: float, operation: str) -> float:

    if operation == "+":
        return num1 + num2

    elif operation == "-":
        return num1 - num2

    elif operation == "*":
        return num1 * num2

    elif operation == "/":
        if num2 == 0:
            raise ZeroDivisionError(
                "Cannot divide by zero."
            )

        return num1 / num2

    else:
        # Raise custom exception
        raise InvalidOperationError(
            f"Unsupported operation: {operation}"
        )


# ==========================================
# Main program
# ==========================================

while True:

    try:
        print("\n===== CALCULATOR =====")

        # Ask for first number
        num1 = float(
            input("Enter the first numeric value: ")
        )

        # Ask for second number
        num2 = float(
            input("Enter the second numeric value: ")
        )

        # Ask for operation
        operation = input(
            "Enter operation (+, -, *, /): "
        ).strip()

        # Perform calculation
        result = calculate(
            num1,
            num2,
            operation
        )

        print(
            f"Result: {num1} {operation} "
            f"{num2} = {result}"
        )

    except ValueError:
        print(
            "Invalid numeric input. "
            "Please enter numbers only."
        )

    except ZeroDivisionError as error:
        print(f"Error: {error}")

    except InvalidOperationError as error:
        print(f"Error: {error}")

    finally:
        # This runs after every calculation attempt
        print(
            "Calculation attempt completed."
        )

    # Ask whether the user wants to retry
    choice = input(
        "\nDo you want to perform another calculation? "
        "(y/n): "
    ).strip().lower()

    if choice != "y":
        print("Calculator closed.")
        break
