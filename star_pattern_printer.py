print("Welcome to the star pattern printer!")
print("Enter the number of rows for the star pattern:")
rows = (input())
rows = rows.strip()

try:
    if rows == "":
        raise ValueError("Input cannot be empty.")

    rows = int(rows)

    if rows <= 0:
        raise ValueError("Number of rows must be greater than zero.")

except ValueError as e:
    print(f"Invalid input: {e}")
else:
    for i in range(1, rows + 1):
        print("*" * i)

