from collections import Counter
words = input("Enter sentence: ").split()
pairs = [(words[i], words[i+1]) for i in range(len(words)-1)]
count = Counter(pairs)
print("Word pairs count:", dict(count))
