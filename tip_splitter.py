
print("Welcome to the Tip Splitter!")

try:
    total_bill = float(input("Enter total bill amount: "))
    tip_percentage = float(input("Enter tip percentage: "))
    num_people = int(input("Enter number of people: "))

    # Input validation
    if total_bill <= 0:
        raise ValueError("Bill must be greater than zero.")

    if tip_percentage < 0:
        raise ValueError("Tip cannot be negative.")

    if num_people <= 0:
        raise ValueError("Number of people must be greater than zero.")

    # Calculations
    tip_amount = total_bill * (tip_percentage / 100)

    final_bill = total_bill + tip_amount

    amount_per_person = final_bill / num_people

    # Display results
    print("\n----- BILL SUMMARY -----")
    print(f"Tip amount: ₹{tip_amount:.2f}")
    print(f"Total bill: ₹{final_bill:.2f}")
    print(f"Each person pays: ₹{amount_per_person:.2f}")

except ValueError as e:
    print(f"Invalid input: {e}")
