tuples_list = [tuple(map(int, x.split())) for x in input("Enter tuples separated by comma: ").split(',')]
freq = {}
for t in tuples_list:
    freq[t] = freq.get(t, 0) + 1
print("Tuple frequencies:", freq)
