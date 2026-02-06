list1 = list(map(int, input("Enter list 1: ").split()))
list2 = list(map(int, input("Enter list 2: ").split()))

if len(list1) == len(list2) and any(list1 == list2[i:] + list2[:i] for i in range(len(list2))):
    print("List2 is a cyclic rotation of List1")
else:
    print("Not a cyclic rotation")
