


# Function to perform addition
def Addition(a, b):
    # Adding two numbers
    result = a + b
    # Printing the result of the addition
    print(f"Addition: {a} + {b} = {result}")
    return result

# Function to perform subtraction
def Subtraction(a, b):
    # Subtracting the second number from the first
    result = a - b
    # Printing the result of the subtraction
    print(f"Subtraction: {a} - {b} = {result}")
    return result

# Function to perform multiplication
def Multiplication(a, b):
    # Multiplying two numbers
    result = a * b
    # Printing the result of multiplication
    print(f"Multiplication: {a} * {b} = {result}")
    return result

# Function to perform division
def Division(a, b):
    # Checking if the divisor is not zero to avoid zero error
    if b != 0:
        # Dividing two numbers
        result = a / b
        # Printing the result of division
        print(f"Division: {a} / {b} = {result}")
        return result
    else:
        print("Error: Division by zero is not allowed")
        return None

# Function to perform modulus operation
def Modulus(a, b):
    # Calculating the remainder of the division of the first number by the second
    result = a % b
    # Printing the result of the modulus operation
    print(f"Modulus: {a} % {b} = {result}")
    return result

# Function to perform exponentiation
def Exponentiation(a, b):
    # Raising the first number to the power of the second number
    result = a ** b
    # Printing the result of the exponentiation
    print(f"Exponentiation: {a} ** {b} = {result}")
    return result

# Function to perform floor division
def FloorDivision(a, b):
    # Checking if the divisor is not zero to avoid division by zero error
    if b != 0:
        # Performing floor division (division that rounds down to the nearest integer)
        result = a // b
        # Printing the result of floor division
        print(f"Floor Division: {a} // {b} = {result}")
        return result
    else:
        print("Error: Division by zero is not allowed")
        return None

# Main function to demonstrate the arithmetic operations
def main():
    # Defining two numbers to use in the operations
    a = 10
    b = 3

    # Introduction message
    print("Let's learn about basic arithmetic operations in Python!\n")
    
    # Demonstrating each arithmetic operation
    Addition(a, b)
    Subtraction(a, b)
    Multiplication(a, b)
    Division(a, b)
    Modulus(a, b)
    Exponentiation(a, b)
    FloorDivision(a, b)

# Ensuring the main function runs when the script is executed
if __name__ == "__main__":
    main()


