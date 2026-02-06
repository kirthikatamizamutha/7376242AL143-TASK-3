list1=list(map(int, input("Enter elements of list 1: ").split()))
list2=list(map(int, input("Enter elements of list 2: ").split()))
list3=list(map(int, input("Enter elements of list 3: ").split()))
common=list(set(list1) & set(list2) & set(list3))

print("Common elements:", common)
