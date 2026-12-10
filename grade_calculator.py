
def validate_marks(marks):
    """Validate marks and return them as a number."""

    marks = marks.strip()

    if marks == "":
        raise ValueError("Marks cannot be empty.")

    marks = float(marks)

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")

    if not marks.is_integer():
        raise ValueError("Marks must be a whole number.")

    return int(marks)


def calculate_grade(marks):
    """Calculate and return the grade based on marks."""

    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"


# Main program
marks = input("Enter your marks: ")

try:
    marks = validate_marks(marks)
    grade = calculate_grade(marks)

except ValueError as e:
    print(f"Invalid input: {e}")

else:
    print(f"Grade: {grade}")

   

