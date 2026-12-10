print("Welcome to prime number checker!")
num = input("Enter a number: ")
num = num.strip()
try:
    if num == "":
        raise ValueError("Number cannot be empty.")
    num = int(num)
    
except ValueError as e:
    print(f"Invalid input: {e}")

else:
    is_prime = True
    if (num == 1 OR num == 0) OR (num < 0):
        print("Neither prime nor composite.")
    else:
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

    if is_prime:
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")