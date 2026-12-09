marks = input("Enter your marks: ")
marks = marks.strip()

try:
    if marks == "":
        raise ValueError("Marks cannot be empty.")

    marks = float(marks)

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")

    if marks != int(marks):
        raise ValueError("Marks must be a whole number.")

except ValueError as e:
    print(f"Invalid input: {e}")

else:
    # Put your grade calculation here
    if marks >= 90:
        print("Grade: A")
    elif marks >= 80:
        print("Grade: B")   
    elif marks >= 70:
        print("Grade: C")
    elif marks >= 60:
        print("Grade: D")
    else:
        print("Grade: F")
   

