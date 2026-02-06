n=int(input("Enter number of sentences: "))
vocab=set()
for _ in range(n):
    vocab.update(input().lower().split())
print("Unique words:", vocab)
