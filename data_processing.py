
# Function to calculate the average grade
def get_average_grade(grades_tuple):
    try:
        average = sum(grades_tuple) / len(grades_tuple)
        return average

    except ZeroDivisionError:
        print("Warning: Cannot calculate the average of an empty grade tuple.")
        return None


# Create a dictionary of courses and their grades
# Each course contains a tuple of student grades.
course_grades = {
    "Math": (85, 90, 80, 86),
    "Science": (92, 88, 95, 90),
    "History": (78, 82, 85, 80),
    "English": ()  # Empty tuple to test exception handling
}


# Loop through each course and calculate the average
print("Course Grade Averages:")
print("----------------------")

for course, grades_tuple in course_grades.items():

    # Call the function to calculate the average
    average = get_average_grade(grades_tuple)

    # Check whether an average was returned
    if average is not None:
        print(f"The average grade for {course} is {average:.1f}")
    else:
        print(f"The average grade for {course} could not be calculated.")
