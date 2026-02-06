students={}
n=int(input("Enter number of students: "))
for _ in range(n):
    name=input("Enter student name: ")
    marks=list(map(int, input("Enter marks separated by space: ").split()))
    students[name]=marks

averages={name: sum(marks)/len(marks) for name, marks in students.items()}

print("Student averages:", averages)
