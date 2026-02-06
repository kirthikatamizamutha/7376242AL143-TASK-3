tuples_list = [tuple(map(int, x.split())) for x in input().split(',')]
unique = []
seen = set()
for t in tuples_list:
    s = tuple(sorted(t))
    if s not in seen:
        seen.add(s)
        unique.append(t)
print("Unique tuple pairs:", unique)
