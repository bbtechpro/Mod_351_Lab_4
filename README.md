Instructions and Tasks
Part 1: Writing and Using Functions
Write a script basic_functions.py that defines and uses simple functions:

Define a function greet_user() that takes a name (string) as a parameter and prints a greeting, e.g., "Hello, <name>! Welcome!". If no name is provided (you can simulate this by calling greet_user() with an empty string or by using a default parameter value), it should print "Hello! Welcome!".
Define a function add_two_numbers(a, b) that returns the sum of two numbers a and b.
Define a function is_even(num) that returns True if num is even or False otherwise.
In the main part of the script (outside the functions), demonstrate each function:
Call greet_user() with a sample name and without a name.
Call add_two_numbers() with two numbers, print the result.
Call is_even() on a couple of numbers (one even, one odd) and print the results in a descriptive way (e.g., "4 is even: True").
Include comments explaining what each function is intended to do. Use appropriate return statements for functions 2 and 3, and show that the returned values can be stored in variables or used in expressions.

Create a script calc_with_functions.py that refactors the calculator from Module 2 (Task 2.3) using functions:

Write separate functions for each operation: add(a,b), subtract(a,b), multiply(a,b), divide(a,b) – each returning the result.
Write a calculate(a, b, op) function that takes two numbers and a symbol for operation, and uses if/elif to call the correct operation function. It should handle an invalid operation by returning or printing an error message.
In the main program, ask the user for two numbers and an operation (just like before), but now use the calculate function to get the result and print it.
Add exception handling to gracefully handle errors such as division by zero or invalid numeric input. Use try/except around the input conversion and the division operation at minimum.
This task will demonstrate functions calling other functions and basic exception handling.

Part 2: Tuples and Dictionaries
Write a script tuples_dicts.py that:

Creates a tuple months containing the names of the twelve months.
Prints the first and last month from the tuple (index 0 and index -1).
Attempts to modify the tuple (e.g., months[0] = "NewMonth") inside a try/except block to demonstrate that tuples are immutable. Catch the exception and print a message like: "Tuples are immutable, error: <error_message>".
Creates a dictionary students where keys are student names and values are their grades (choose 3-5 sample name-grade pairs).
Adds a new student and grade to the dictionary, then prints all student names and grades.
Updates one of the existing student’s grades, then prints the updated entry.
Uses a loop to print out each student’s name and grade in a formatted way, e.g., "Alice: 90".
Create a script data_processing.py that simulates a simple data processing scenario:

Define a function get_average_grade(grades_tuple) that takes a tuple of numeric grades and returns the average. Include a try/except to handle the case if the tuple is empty (to avoid division by zero), returning None or printing a warning in that case.
Define a dictionary course_grades where keys are course names (e.g., “Math”, “Science”, “History”) and values are tuples of grades.
Use a loop to iterate over course_grades. For each course, call get_average_grade(grades_tuple) and print a message like: "The average grade for Math is 85.2". Handle any None values or exceptions gracefully.
Intentionally include an edge case, such as one course having an empty tuple of grades, to demonstrate your exception handling works.
Part 3: Exception Handling (Additional Focus)
Write a script exception_demo.py that contains the following:

A function safe_divide(a, b) that returns the result of a / b if b is not zero. If b is zero, the function should raise a ValueError with a message like “Cannot divide by zero”.
Use a try/except structure to call safe_divide with some test values that include a zero divisor. Catch the ValueError and print an error message to the user.
Include a finally clause in the try/except that prints a message like “Division operation completed” whether or not an error occurred.
Also demonstrate catching a generic exception by performing an unsafe operation (for example, converting an invalid string to int in a try block) and catching the generic Exception to print a message.
This will showcase your understanding of raising and catching exceptions.

Submission
Submit all required scripts: basic_functions.py, calc_with_functions.py, tuples_dicts.py, data_processing.py, and exception_demo.py via a link to a single GitHub repository containing all the files.. Provide sample outputs and any notes on what you learned in each part, especially noting how exceptions were caught and handled. Ensure all code is well-commented to explain functions, parameters, return values, and exception handling.