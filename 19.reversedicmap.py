d={}
n=int(input("Enter number of key-value pairs: "))
for _ in range(n):
    key=input("Enter key: ")
    value=input("Enter value: ")
    d[key]=value
rev_d={v: k for k, v in d.items()}
print("Reversed dictionary:", rev_d)
