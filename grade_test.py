# grade_test.py - boundary tests for grade()
def grade(average):
    """Return the letter grade for an average."""
    if average >= 17:
        return "A"
    elif average >= 14:
        return "B"
    elif average >= 10:
        return "C"
    else:
        return "F"


print(17, grade(17))
print(16.99, grade(16.99))
print(14, grade(14))
print(13.99, grade(13.99))
print(10, grade(10))
print(9.99, grade(9.99))
