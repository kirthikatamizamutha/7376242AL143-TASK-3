tuples_list = [tuple(input("Enter name and score separated by space: ").split()) for _ in range(int(input("Number of tuples: ")))]
tuples_list = [(name, int(score)) for name, score in tuples_list]
tuples_list.sort(key=lambda x: x[1], reverse=True)
print("Sorted list:", tuples_list)
