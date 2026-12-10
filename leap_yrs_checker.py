def validate_year(year):
    year = year.strip()
    if year == "":
        raise ValueError("Year cannot be empty.")
    year = int(year)
    if year <= 0:
        raise ValueError("Year must be greater than zero.")
    return int(year)

def is_leap_year(year):
    """Check if a year is a leap year."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


print("This is a simple leap year checker.")
year = input("Enter a year: ")

try:
    year = validate_year(year)
    result = is_leap_year(year)
except ValueError as e:
    print(f"Invalid input: {e}")

else:
    if result:
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")