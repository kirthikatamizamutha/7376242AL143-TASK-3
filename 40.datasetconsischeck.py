records=[]
n=int(input("Number of records: "))
for _ in range(n):
    d=dict(input("Enter key:value pairs separated by space: ").split(':') for _ in range(int(input("Pairs in record: "))) )
    records.append(d)
keys_set=set(tuple(sorted(r.keys())) for r in records)
print("Consistent:", len(keys_set)==1)
