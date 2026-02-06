list1=list(map(int, input("Enter elements of list 1: ").split()))
list2=list(map(int, input("Enter elements of list 2: ").split()))
sym_diff=list(set(list1) ^ set(list2))
print("Symmetric difference:", sym_diff)
