arr=list(map(int, input("Enter numbers: ").split()))
has_duplicates=len(arr)!=len(set(arr))
print("Contains duplicates:", has_duplicates)
