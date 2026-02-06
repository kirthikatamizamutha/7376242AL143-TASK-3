required = {k:int(v) for k,v in [input("Enter skill weight: ").split() for _ in range(int(input("Number of required skills: ")))]}
candidate = {k:int(v) for k,v in [input("Enter skill proficiency: ").split() for _ in range(int(input("Number of candidate skills: ")))]}
score = sum(required[k]*candidate[k] for k in required if k in candidate)
print("Match score:", score)
