students=[]
n = int(input("Number of students: "))
for _ in range(n):
    name = input("Enter name: ")
    marks = float(input("Marks: "))
    attendance = float(input("Attendance: "))
    students.append({"name":name,"marks":marks,"attendance":attendance})
performance = {s["name"]: s["marks"]*0.7 + s["attendance"]*0.3 for s in students}
topper = max(performance, key=performance.get)
print("Performance index:", performance)
print("Topper:", topper)
