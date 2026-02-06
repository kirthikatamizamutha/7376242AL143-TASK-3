num=int(input())
a=[]
for i in range(num):
    a.append(int(input()))
min1=a[0]
min2=a[1]
for i in range(num):
    if a[i]<min1:
        min2=min1
        min1=a[i]
    elif a[i]<min2 and a[i]!=min1:
        min2=a[i]
print(min2)            