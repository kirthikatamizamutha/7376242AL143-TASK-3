arr=list(map(int, input("Enter elements: ").split()))
result=[]
for i in arr:
    if not result or result[-1]!=i:
        result.append(i)
print("List after removing consecutive duplicates:", result)
