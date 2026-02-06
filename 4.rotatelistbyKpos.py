
num=int(input("Enter number of elements: "))
lst=[]

print("Enter elements:")
for i in range(num):
    lst.append(int(input()))
K=int(input("Enter number of positions to rotate: "))
K=K%num
rotated=lst[-K:]+lst[:-K]

print("Rotated list:", rotated)
