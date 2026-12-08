def calculate_bmi(weight, height):
    """
    Calculate the Body Mass Index (BMI) given weight and height.

    Parameters:
    weight (float): Weight in kilograms.
    height (float): Height in meters.

    Returns:
    float: The calculated BMI.
    """
    if height <= 0:
        raise ValueError("Height must be greater than zero.")
    
    bmi = weight / (height ** 2)
    return bmi

print("Welcome to the BMI Calculator!")
print("Please enter your weight in kilograms:")
weight = float(input())
print("Please enter your height in meters:")
height = float(input())

try:
    bmi = calculate_bmi(weight, height)
    print(f"Your BMI is: {bmi:.2f}")
except ValueError as e:
    print(f"Error: {e}")