# Christine Melendez
# CIS261
# WK10 VIBE Coding
#
# VIBE coding process: GitHub Copilot was used to generate the initial
# Student Grade Calculator. Manual testing covered multiple students,
# average calculations, letter grades, and invalid input: zero students,
# grades above 100, negative grades, and non-numerical entries. Both tests
# passed successfully.


# Validate and return a positive whole number, such as a student or grade count.
def get_positive_integer(prompt):
    """Keep asking until the user enters a whole number greater than zero."""
    while True:
        try:
            number = int(input(prompt))
            if number > 0:
                return number
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid whole number.")


# Validate and return one numerical grade from 0 through 100.
def get_grade(prompt):
    """Keep asking until the user enters a grade from 0 to 100."""
    while True:
        try:
            grade = float(input(prompt))
            if 0 <= grade <= 100:
                return grade
            print("Please enter a grade between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


# Calculate and return the mean of a student's grades.
def calculate_average(grades):
    """Return the average of a list of grades."""
    return sum(grades) / len(grades)


# Match a numeric average to its corresponding letter grade.
def get_letter_grade(average):
    """Convert a numeric average to a letter grade."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Run the program by collecting student information and displaying results.
def main():
    """Collect student grades and display each student's results."""
    print("Student Grade Calculator")
    student_count = get_positive_integer("How many students? ")

    # Collect each student's name and grades, then calculate their result.
    for student_number in range(1, student_count + 1):
        print(f"\nStudent {student_number}")
        while True:
            name = input("Enter the student's name: ").strip()
            if name:
                break
            print("The student's name cannot be blank.")

        grade_count = get_positive_integer(
            f"How many grades should be entered for {name}? "
        )
        grades = []

        for grade_number in range(1, grade_count + 1):
            grade = get_grade(f"Enter grade {grade_number} (0-100): ")
            grades.append(grade)

        average = calculate_average(grades)
        letter_grade = get_letter_grade(average)
        print(f"{name}'s average: {average:.2f}")
        print(f"{name}'s letter grade: {letter_grade}")


if __name__ == "__main__":
    main()