arr=list(map(int, input("Enter elements of the list: ").split()))
evens=[x for x in arr if x % 2 == 0]
odds=[x for x in arr if x % 2 != 0]
print("Even numbers:", evens)
print("Odd numbers:", odds)
