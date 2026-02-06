config = {k:v for k,v in [input("Enter key value: ").split() for _ in range(int(input("Number of config items: ")))]}
required = set(input("Enter required keys: ").split())
missing = required - config.keys()
extra = config.keys() - required
print("Missing keys:", missing)
print("Extra keys:", extra)
