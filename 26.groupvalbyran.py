marks=list(map(int, input("Enter marks: ").split()))
groups={"<50": [], "50-74": [], ">=75": []}
for mark in marks:
    if mark<50:
        groups["<50"].append(mark)
    elif 50<=mark<=74:
        groups["50-74"].append(mark)
    else:
        groups[">=75"].append(mark)
print("Grouped marks:", groups)
