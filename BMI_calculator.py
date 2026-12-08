def calculate_bmi(weight, height):
    """
    Calculate the Body Mass Index (BMI) given weight and height.

    Parameters:
    weight (float): Weight in kilograms.
    height (float): Height in meters.

    Returns:
    float: The calculated BMI.
    """
    if weight <= 0:
        raise ValueError("Weight must be greater than zero.")
    
    if height <= 0:
        raise ValueError("Height must be greater than zero.")
    
    bmi = weight / (height ** 2)
    return bmi


print("Welcome to the BMI Calculator!")

try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))

    bmi = calculate_bmi(weight, height)

    print(f"\nYour BMI is: {bmi:.2f}")

    if bmi < 18.5:
        print("Category: Underweight")
    elif bmi < 25:
        print("Category: Normal weight")
    elif bmi < 30:
        print("Category: Overweight")
    else:
        print("Category: Obesity")

except ValueError as e:
    print(f"Error: {e}")
