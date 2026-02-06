n = int(input("Number of students: "))
records = []
for _ in range(n):
    name, dept, marks = input("Enter name dept marks: ").split()
    records.append({"name":name,"dept":dept,"marks":int(marks)})
topper = {}
for r in records:
    if r["dept"] not in topper or r["marks"] > topper[r["dept"]]["marks"]:
        topper[r["dept"]] = r
print("Department toppers:", {k:v["name"] for k,v in topper.items()})
