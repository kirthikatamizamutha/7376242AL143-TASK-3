required = set(input("Enter required skills: ").split())
student = set(input("Enter student skills: ").split())
missing = required - student
extra = student - required
print("Missing skills:", missing)
print("Extra skills:", extra)
