from collections import Counter
arr=list(map(int, input("Enter numbers: ").split()))
k=int(input("Enter K: "))
freq=Counter(arr)
top_k=[x for x,_ in freq.most_common(k)]
print("Top K frequent elements:", top_k)
