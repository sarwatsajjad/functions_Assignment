# grade(marks) returns A (80+), B (70–79), C (60–69), D (50–59) or F (below 50). 

def grade(marks):
    if marks > 80:
        return "A"
    elif marks <= 79 and marks >70 :
        return "B"
    elif marks <= 69 and marks >60 :
        return "C"
    elif marks <= 59 and marks >50 :
        return "D"
    else:
        return "F"
    
print(grade(85), grade(72), grade(41)) 