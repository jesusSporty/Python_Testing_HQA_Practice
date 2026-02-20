def score_to_be_graded(score):
    if type(score) is not int:
        print("Error: score must be an integer, please add it, Jesus ask you to")
        return

    if score < 0 or score > 100:
        print("Error: score must be between 0 and 100, you are a tester I see")
        return

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


value = input("Enter score (0-100): ").strip()

if value.isdigit():
    print("Your grade is:", score_to_be_graded(int(value)))
else:
    print("Error: score must be an integer")


# Tests
print(score_to_be_graded(95))  # A
print(score_to_be_graded(84))  # B
print(score_to_be_graded(70))  # C
print(score_to_be_graded(60))  # D
print(score_to_be_graded(59))  # F
