words=input("Enter words: ").split()
groups={}
for w in words:
    groups.setdefault(len(w), []).append(w)
print("Grouped by length:", groups)
