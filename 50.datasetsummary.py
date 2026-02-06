n = int(input("Number of rows: "))
dataset = []
for _ in range(n):
    d = {k:v for k,v in [input("Enter key:value pairs: ").split(':') for _ in range(int(input("Pairs in row: ")))]}
    dataset.append(d)
summary = {"rows":n,"unique_values":{}}
for k in dataset[0].keys():
    summary["unique_values"][k] = len(set(d[k] for d in dataset))
print("Dataset summary:", summary)
