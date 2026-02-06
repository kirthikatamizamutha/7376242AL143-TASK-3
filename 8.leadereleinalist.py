arr=list(map(int, input("Enter elements: ").split()))
leaders=[]
for i in range(len(arr)):
    if arr[i]>max(arr[i+1:]+[-float('inf')]):
        leaders.append(arr[i])
print("Leader elements:", leaders)
