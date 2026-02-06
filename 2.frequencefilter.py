num=int(input())
a=[]
for i in range(num):
    a.append(int(input()))
result=[]
for i in a:
    if a.count(i)==1:
        result.append(i)
print(result)
