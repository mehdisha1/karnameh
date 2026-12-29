# report_card.py - class report card
MIN_SCORE = 0
MAX_SCORE = 20
PASS_MARK = 10    # average needed to pass
NAME_WIDTH = 16   # longer names are cut in the report
WIDTH = 32        # width of the printed lines


def is_valid_name(text):
    """Return True if the name has only letters and spaces and is not empty."""
    return text.replace(" ", "").isalpha()


def read_name(prompt):
    """Ask until the name is valid; return it cleaned, or "end" to finish."""
    while True:
        text = input(prompt).strip()
        if text.lower() == "end":
            return "end"
        if is_valid_name(text):
            return text.title()
        print("Use letters and spaces only.")


def read_score(prompt):
    """Ask until the score is a whole number from 0 to 20; return it."""
    while True:
        text = input(prompt).strip()
        if text.isdecimal() and MIN_SCORE <= int(text) <= MAX_SCORE:
            return int(text)
        print("Please enter a whole number from 0 to 20.")


def grade(average):
    """Return the letter grade for an average."""
    if average >= 17:
        return "A"
    elif average >= 14:
        return "B"
    elif average >= PASS_MARK:
        return "C"
    else:
        return "F"


def print_report(report):
    """Print the table of students."""
    print()
    print(" REPORT CARD ".center(WIDTH, "="))
    print(f"{'Name':<{NAME_WIDTH}}{'Average':>9}{'Grade':>7}")
    print("-" * WIDTH)
    print(report, end="")
    print("-" * WIDTH)


def main():
    student_count = 0
    score_total = 0    # sum of all scores of all students
    passed_count = 0
    a_count = 0
    b_count = 0
    c_count = 0
    f_count = 0
    best_name = ""
    best_avg = -1      # -1 so the first student always becomes the best
    report = ""        # one text line per student

    print(' Type "end" as the name to finish.')

    while True:
        print()
        name = read_name("Student name: ")
        if name == "end":
            break

        s1 = read_score("Score 1 (0-20): ")
        s2 = read_score("Score 2 (0-20): ")
        s3 = read_score("Score 3 (0-20): ")

        average = round((s1 + s2 + s3) / 3, 2)
        letter = grade(average)
        print(f"{name}: average {average:.2f}, grade {letter}")

        student_count += 1
        score_total += s1 + s2 + s3
        if average >= PASS_MARK:
            passed_count += 1

        if letter == "A":
            a_count += 1
        elif letter == "B":
            b_count += 1
        elif letter == "C":
            c_count += 1
        else:
            f_count += 1

        if average > best_avg:
            best_avg = average
            best_name = name

        report += f"{name[:NAME_WIDTH]:<{NAME_WIDTH}}{average:>9.2f}{letter:>7}\n"

    if student_count == 0:
        print("No students were recorded.")
    else:
        class_average = score_total / (3 * student_count)
        print_report(report)
        print(f"{'Students':<14}: {student_count}")
        print(f"{'Class average':<14}: {class_average:.2f}")
        print(f"{'Best student':<14}: {best_name} ({best_avg:.2f})")
        print(f"{'Passed':<14}: {passed_count}")
        print(f"{'A/B/C/F':<14}: {a_count} / {b_count} / {c_count} / {f_count}")


main()
