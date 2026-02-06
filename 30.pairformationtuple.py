numbers = list(map(int, input("Enter numbers: ").split()))
pairs = [(x, x**2) for x in numbers]
print("Pairs:", pairs)
