data=list(map(int, input("Enter elements of data list: ").split()))
remove_list=list(map(int, input("Enter elements to remove: ").split()))

result=[x for x in data if x not in remove_list]
print("Updated data list:", result)
