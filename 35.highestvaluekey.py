d={}
for _ in range(int(input("Number of key-value pairs: "))):
    k=input("Enter key: ")
    v=int(input("Enter value: "))
    d[k]=v
max_key=max(d, key=d.get)
print("Key with highest value:", max_key)
