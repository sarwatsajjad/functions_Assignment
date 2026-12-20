def grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"
def report_card(name, *marks):
    total = 0
    for mark in marks:
        total += mark
    average = total / len(marks)
    letter = grade(average)
    return f"{name}: total {total}, average {average:.1f}, grade {letter}"


print(report_card("Ayesha", 78, 85, 92))