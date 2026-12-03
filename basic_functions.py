
# Function 1: Greet the user by name
# If no name is provided, print a general greeting.

def greet_user(name=""):
    if name:
        print("Hello,", name + "! Welcome!")
    else:
        print("Hello! Welcome!")


# Function 2: Add two numbers
# Accepts two numbers and returns their sum.

def add_two_numbers(a, b):
    return a + b


# Function 3: Check whether a number is even
# Returns True if the number is even, otherwise False.

def is_even(num):
    return num % 2 == 0


# --------------------------------
# Main Program
# --------------------------------

# Demonstrate the greet_user() function
print("Greeting Examples:")
greet_user("Billy")
greet_user()


# Demonstrate the add_two_numbers() function
print("\nAddition Example:")
result = add_two_numbers(10, 15)
print("The sum of 10 and 15 is:", result)


# Demonstrate the is_even() function
print("\nEven or Odd Examples:")
number1 = 4
number2 = 7

print(number1, "is even:", is_even(number1))
print(number2, "is even:", is_even(number2))
