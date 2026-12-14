# Christine Melendez
# CIS261
# WK10 VIBE Coding
#
# AI prompt for this VIBE update:
# "Review my existing CIS261_WK10_VIBE.py Student Grade Calculator. My
# professor confirmed that all required features work correctly, but requested
# better code organization and documentation of my VIBE coding process.
# Please make the following improvements:
# - Preserve all existing functionality.
# - Break the student entry and search logic in the main function into
#   separate, reusable functions.
# - Add clear comments explaining each function.
# - Document this AI prompt, the changes generated, and the purpose of those
#   changes in the Python file.
# - Preserve my name, course number, and assignment title.
# - Keep the existing student records and file format.
# - Do not claim that testing has been completed until I actually test the
#   changes.
# - Keep the code simple and appropriate for a beginner Python programming
#   course."
#
# Changes generated: student entry and search workflows were moved into
# separate functions, leaving main() to handle the menu choice and final
# summaries.
# Purpose: make each workflow reusable and the main function easier to follow
# without changing the calculator's features, student records, or file format.
#
# Final Manual Testing - December 13, 2026
# Manually tested loading existing records, adding students, calculating
# averages and letter grades, case-insensitive searching, saving and reloading
# records, and displaying class statistics.
# Taylor Brown returned an average of 88.33 with a B.
# Jordan Lee returned an average of 90.00 with an A.
# The program displayed eight student records successfully.

RECORDS_FILE = "student_grades.txt"


# Convert three test scores into their average.
def calculate_average(scores):
    return sum(scores) / len(scores)


# Match a numeric average to its corresponding letter grade.
def get_letter_grade(average):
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


# Ask again until the user enters a nonblank value without the file delimiter.
def get_non_empty_text(prompt):
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be blank.")
        elif "|" in value:
            print("Please do not use the | character.")
        else:
            return value


# Collect a valid test score between 0 and 100.
def get_grade(prompt):
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 100:
                return score
            print("Please enter a score from 0 to 100.")
        except ValueError:
            print("Please enter a numerical score.")


# Collect three scores, calculate results, and build one student dictionary.
def create_student_record(name, student_id):
    scores = []
    for test_number in range(1, 4):
        score = get_grade(f"Enter test score {test_number} (0-100): ")
        scores.append(score)

    average = calculate_average(scores)
    return {
        "name": name,
        "student_id": student_id,
        "scores": scores,
        "average": average,
        "letter_grade": get_letter_grade(average),
    }


# Read pipe-delimited student records, skipping malformed lines with a warning.
def load_records(filename):
    records = []
    student_ids = set()

    try:
        with open(filename, "r", encoding="utf-8") as student_file:
            for line_number, line in enumerate(student_file, start=1):
                if not line.strip():
                    continue

                fields = line.rstrip("\r\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name = fields[0].strip()
                student_id = fields[1].strip()
                try:
                    scores = [float(fields[index]) for index in range(2, 5)]
                    saved_average = float(fields[5])
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                saved_grade = fields[6].strip()
                scores_are_valid = all(0 <= score <= 100 for score in scores)
                average_is_valid = 0 <= saved_average <= 100
                grade_is_valid = saved_grade in ("A", "B", "C", "D", "F")
                if (
                    not name
                    or not student_id
                    or not scores_are_valid
                    or not average_is_valid
                    or not grade_is_valid
                    or student_id in student_ids
                ):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                # Recalculate these values so the scores remain the source of truth.
                average = calculate_average(scores)
                records.append(
                    {
                        "name": name,
                        "student_id": student_id,
                        "scores": scores,
                        "average": average,
                        "letter_grade": get_letter_grade(average),
                    }
                )
                student_ids.add(student_id)
    except FileNotFoundError:
        print(f"No existing {filename} file. Starting with an empty list.")
    except (OSError, UnicodeError) as error:
        print(f"Could not read {filename}: {error}")

    return records


# Save every student using the required pipe-delimited file format.
def save_records(records, filename):
    try:
        with open(filename, "w", encoding="utf-8") as student_file:
            for record in records:
                scores = record["scores"]
                fields = [
                    record["name"],
                    record["student_id"],
                    f"{scores[0]:.2f}",
                    f"{scores[1]:.2f}",
                    f"{scores[2]:.2f}",
                    f"{record['average']:.2f}",
                    record["letter_grade"],
                ]
                student_file.write("|".join(fields) + "\n")
    except OSError as error:
        print(f"Could not save {filename}: {error}")


# Print all student records in aligned columns with scores shown to two decimals.
def display_students(records):
    if not records:
        print("No student records to display.")
        return

    name_width = max(4, max(len(record["name"]) for record in records))
    id_width = max(2, max(len(record["student_id"]) for record in records))
    heading = (
        f"{'Name':<{name_width}} | {'ID':<{id_width}} | "
        f"{'Test 1':>7} | {'Test 2':>7} | {'Test 3':>7} | "
        f"{'Average':>7} | Grade"
    )
    print(heading)
    print("-" * len(heading))

    for record in records:
        scores = record["scores"]
        print(
            f"{record['name']:<{name_width}} | "
            f"{record['student_id']:<{id_width}} | "
            f"{scores[0]:>7.2f} | {scores[1]:>7.2f} | "
            f"{scores[2]:>7.2f} | {record['average']:>7.2f} | "
            f"{record['letter_grade']}"
        )


# Show the highest, lowest, and overall average student averages.
def display_class_statistics(records):
    if not records:
        print("No class statistics are available.")
        return

    highest = max(records, key=lambda record: record["average"])
    lowest = min(records, key=lambda record: record["average"])
    class_average = calculate_average(
        [record["average"] for record in records]
    )
    print(f"Highest average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest average: {lowest['average']:.2f} ({lowest['name']})")
    print(f"Class average: {class_average:.2f}")


# Find and return names containing the search text, ignoring letter case.
def search_students(records, search_name):
    search_text = search_name.casefold()
    return [
        record
        for record in records
        if search_text in record["name"].casefold()
    ]


# Prompt for and add a student's record, rejecting blank names, file delimiters,
# and IDs that are already in use.
def add_student_record(records, name):
    if not name:
        print("Student name cannot be blank.")
        return
    if "|" in name:
        print("Please do not use the | character in a name.")
        return

    while True:
        student_id = get_non_empty_text("Enter the student ID: ")
        if any(record["student_id"] == student_id for record in records):
            print("That student ID is already in use.")
        else:
            break

    record = create_student_record(name, student_id)
    records.append(record)
    save_records(records, RECORDS_FILE)
    print(f"Added {name}'s record.")


# Prompt for a name and display matching student records, ignoring letter case.
def search_for_student(records):
    search_name = input("Enter a name to search for: ").strip()
    if not search_name:
        print("Search name cannot be blank.")
        return

    matches = search_students(records, search_name)
    if matches:
        display_students(matches)
    else:
        print("No matching students were found.")


# Run the entry and search loop, then display the final table and statistics.
def main():
    print("Student Grade Calculator")
    records = load_records(RECORDS_FILE)
    print(f"Loaded {len(records)} student record(s).")
    print("Enter a student name to add a record.")
    print("Type SEARCH to look up a student, or type ESC to finish.")

    while True:
        name = input("Student name (or SEARCH/ESC): ").strip()
        if name.casefold() in ("esc", "\x1b"):
            break
        if name.casefold() == "search":
            search_for_student(records)
            continue
        add_student_record(records, name)

    print("\nAll student records:")
    display_students(records)
    print("\nClass statistics:")
    display_class_statistics(records)


if __name__ == "__main__":
    main()
