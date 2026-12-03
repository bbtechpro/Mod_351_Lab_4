
# --------------------------------
# Part 1: Tuples
# --------------------------------

# 1. Create a tuple containing the twelve months
months = (
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
)

# 2. Print the first and last month
print("First month:", months[0])
print("Last month:", months[-1])

# 3. Attempt to modify the tuple
try:
    months[0] = "NewMonth"
except TypeError as error:
    print("Tuples are immutable, error:", error)


# --------------------------------
# Part 2: Dictionaries
# --------------------------------

# 4. Create a dictionary of students and grades
students = {
    "Alice": 90,
    "Bob": 85,
    "Charlie": 78,
    "David": 92
}

# 5. Add a new student and grade
students["Emily"] = 88

print("\nAll students and grades:")
print(students)

# 6. Update an existing student's grade
students["Bob"] = 95

print("\nUpdated student entry:")
print("Bob:", students["Bob"])


# 7. Loop through the dictionary and print each student
print("\nStudent Grades:")

for name, grade in students.items():
    print(name + ":", grade)
