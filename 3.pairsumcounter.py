
num=int(input("Enter number of elements: "))
a=[]
print("Enter elements:")
for i in range(num):
    a.append(int(input()))
K = int(input("Enter target sum K: "))
count=0
for i in range(num):
    for j in range(i+1, num):
        if a[i]+a[j]==K:
            count+=1
print("Number of pairs:", count)
