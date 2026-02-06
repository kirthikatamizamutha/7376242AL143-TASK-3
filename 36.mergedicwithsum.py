d1={k:int(v) for k,v in [input("Enter key value for dict1: ").split() for _ in range(int(input("Number of keys: "))) ] }
d2={k:int(v) for k,v in [input("Enter key value for dict2: ").split() for _ in range(int(input("Number of keys: "))) ] }
merged={k: d1[k]+d2[k] for k in d1}
print("Merged dictionary:", merged)
