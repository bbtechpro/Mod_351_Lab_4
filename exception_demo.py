def safe_divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Test safe_divide with a valid division
try:
    result = safe_divide(10, 2)
    print("Result:", result)

except ValueError as error:
    print("Error:", error)

finally:
    print("Division operation completed")


print()  # Blank line for readability


# Test safe_divide with a zero divisor
try:
    result = safe_divide(10, 0)
    print("Result:", result)

except ValueError as error:
    print("Error:", error)

finally:
    print("Division operation completed")


print()  # Blank line for readability


# Demonstrate catching a generic exception
try:
    number = int("hello")
    print("Converted number:", number)

except Exception as error:
    print("An unexpected error occurred:", error)
finally:
    print("Done")