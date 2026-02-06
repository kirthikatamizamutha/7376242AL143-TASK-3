
n=int(input("Enter number of sublists: "))

nested_list=[]
for i in range(n):
    sublist=input(f"Enter elements of sublist {i+1} separated by space: ").split()
   
    nested_list.append([int(x) for x in sublist])
flat_list = [item for sublist in nested_list for item in sublist]
print("Flattened list:", flat_list)
