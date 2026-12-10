
print("Welcome to multiplication table generator!")

number = input("Enter a number to generate its multiplication table: ")
number = number.strip()

try:
    if number == "":
        raise ValueError("Input cannot be empty.")

    number = int(number)

    if number < 0:
        raise ValueError("Please enter a non-negative integer.")

except ValueError as e:
    print(f"Invalid input: {e}")

else:
    print(f"Multiplication table for {number}:")

    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")
