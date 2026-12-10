def validate_input(user_input):
    """
    Validates the user input to ensure it is a non-negative integer.
    """

    user_input = user_input.strip()

    if user_input == "":
        raise ValueError("Input cannot be empty.")

    try:
        number = int(user_input)
    except ValueError:
        raise ValueError("Please enter a valid integer.")

    if number < 0:
        raise ValueError("Please enter a non-negative integer.")

    return number


print("Welcome to Multiplication Table Generator!")

user_input = input("Enter a number to generate its multiplication table: ")

try:
    number = validate_input(user_input)

except ValueError as e:
    print(f"Invalid input: {e}")

else:
    print(f"\nMultiplication table for {number}:")

    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")