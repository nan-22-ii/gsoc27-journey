def multiply(a, b):
    """Returns the product of two numbers."""
    return a * b

def add(a,b):
    return a+b

def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    else:
        return a/b
    