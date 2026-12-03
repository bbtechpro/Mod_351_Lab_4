
# Function 1: Addition
def add(a, b):
    return a + b


# Function 2: Subtraction
def subtract(a, b):
    return a - b


# Function 3: Multiplication
def multiply(a, b):
    return a * b


# Function 4: Division
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."


# Function 5: Calculate the result based on the operation
def calculate(a, b, op):
    if op == "+":
        return add(a, b)
    elif op == "-":
        return subtract(a, b)
    elif op == "*":
        return multiply(a, b)
    elif op == "/":
        return divide(a, b)
    else:
        return "Error: Invalid operation selected."


# Main Program
print("Simple Calculator")

try:
    # Ask the user to enter two numbers
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Ask the user to choose an operation
    operation = input("Choose an operation (+, -, *, /): ")

    # Call the calculate function
    result = calculate(num1, num2, operation)

    # Display the result
    print("Result:", result)

except ValueError:
    print("Error: Please enter valid numeric values.")
