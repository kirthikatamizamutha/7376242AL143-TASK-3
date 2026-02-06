features = {k:float(v) for k,v in [input("Enter feature importance: ").split() for _ in range(int(input("Number of features: ")))]}
total = sum(features.values())
normalized = {k:v/total for k,v in features.items()}
print("Normalized importance:", normalized)
