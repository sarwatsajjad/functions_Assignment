
students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)]

result = sorted(students, key = lambda student: student[1] , reverse=True )

print(result)