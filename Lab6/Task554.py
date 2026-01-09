students = {'S 001': ['Math', 'Computer Science'], 'S 002': ['Math', 'English'], 'S 003': ['Philosophy', 'English', 'Physical training']}

print(students)

students_new = {key.replace(' ', ''): value for key, value in students.items()}

print(students_new)