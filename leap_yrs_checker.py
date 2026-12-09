print("This is a simple leap year checker.")
year = input("Enter a year: ")
year = year.strip()

try:
    if year == "":
        raise ValueError("Year cannot be empty.")

    year = int(year)

    if year <= 0:
        raise ValueError("Year must be greater than zero.")
    
except ValueError as e:
    print(f"Invalid input: {e}")

else:
    if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")