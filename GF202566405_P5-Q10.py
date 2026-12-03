import csv

INPUT_FILE = "marks.csv"
RESULT_FILE = "result.txt"
ERROR_FILE = "errors.log"

# True: AB is counted as 0. Change to False to ignore AB.
AB_AS_ZERO = True

SUBJECTS = ("python", "maths", "physics", "english")


def process_results():
    students = []
    errors = []

    try:
        with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                roll = row.get("roll", "").strip()
                name = row.get("name", "").strip()

                try:
                    if not roll or not name:
                        raise ValueError("blank roll number or name")

                    marks = {}

                    for subject in SUBJECTS:
                        raw_mark = (row.get(subject) or "").strip()

                        if raw_mark == "":
                            raise ValueError(f"blank mark in {subject}")

                        if raw_mark.upper() == "AB":
                            if AB_AS_ZERO:
                                marks[subject] = 0
                            else:
                                continue
                        else:
                            mark = int(raw_mark)

                            if mark < 0 or mark > 100:
                                raise ValueError(
                                    f"{subject} mark {mark} is outside 0-100"
                                )

                            marks[subject] = mark

                    if not marks:
                        raise ValueError("no valid subject marks")

                    total = sum(marks.values())
                    percentage = total / len(marks)

                    grade = (
                        "A" if percentage >= 85 else
                        "B" if percentage >= 70 else
                        "C" if percentage >= 55 else
                        "D" if percentage >= 40 else
                        "F"
                    )

                    status = "FAIL" if any(
                        mark < 40 for mark in marks.values()
                    ) else "PASS"

                    students.append({
                        "roll": roll,
                        "name": name,
                        "marks": marks,
                        "summary": (total, percentage, grade),
                        "total": total,
                        "out_of": len(marks) * 100,
                        "percentage": percentage,
                        "grade": grade,
                        "status": status
                    })

                except (ValueError, TypeError) as error:
                    errors.append(
                        f"Roll No. {roll or 'Unknown'}: {error}"
                    )

    except FileNotFoundError:
        print(f"Error: {INPUT_FILE} was not found.")
        return

    except OSError as error:
        print(f"File error: {error}")
        return

    # Write errors.log
    with open(ERROR_FILE, "w", encoding="utf-8") as file:
        if errors:
            file.write("\n".join(errors) + "\n")
        else:
            file.write("No errors found.\n")

    # Write result.txt
    with open(RESULT_FILE, "w", encoding="utf-8") as file:
        file.write("SEMESTER RESULT REPORT\n")
        file.write("=" * 72 + "\n")

        file.write(
            f"AB rule: {'Counted as 0' if AB_AS_ZERO else 'Ignored'}\n\n"
        )

        for student in students:
            file.write(
                f"Roll: {student['roll']} | Name: {student['name']}\n"
            )

            file.write(f"Marks: {student['marks']}\n")

            file.write(
                f"Total: {student['total']}/{student['out_of']}\n"
            )

            file.write(
                f"Percentage: {student['percentage']:.2f}%\n"
            )

            file.write(
                f"Grade: {student['grade']} | "
                f"Result: {student['status']}\n"
            )

            file.write("-" * 72 + "\n")

        if students:
            topper = max(
                students,
                key=lambda student: student["percentage"]
            )

            average = sum(
                student["percentage"] for student in students
            ) / len(students)

            file.write("\nCLASS SUMMARY\n")

            file.write(
                f"Topper: {topper['name']} "
                f"(Roll No. {topper['roll']})\n"
            )

            file.write(
                f"Topper Percentage: {topper['percentage']:.2f}%\n"
            )

            file.write(f"Class Average: {average:.2f}%\n")
            file.write(f"Valid Records: {len(students)}\n")
            file.write(f"Invalid Records: {len(errors)}\n")

        else:
            file.write("\nNo valid student records found.\n")

    # Display output
    print("Result processing completed.")
    print(f"Valid records: {len(students)}")
    print(f"Invalid records: {len(errors)}")

    if students:
        topper = max(
            students,
            key=lambda student: student["percentage"]
        )

        average = sum(
            student["percentage"] for student in students
        ) / len(students)

        print(
            f"Topper: {topper['name']} - "
            f"{topper['percentage']:.2f}%"
        )

        print(f"Class average: {average:.2f}%")

    print(f"Check {RESULT_FILE} and {ERROR_FILE}.")


if __name__ == "__main__":
    process_results()