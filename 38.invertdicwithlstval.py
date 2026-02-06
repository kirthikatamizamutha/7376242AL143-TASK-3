n=int(input("Number of students: "))
d={}
for _ in range(n):
    student, dept=input("Enter student and dept: ").split()
    d[student]=dept
inv={}
for student, dept in d.items():
    inv.setdefault(dept, []).append(student)
print("Inverted dictionary:", inv)
