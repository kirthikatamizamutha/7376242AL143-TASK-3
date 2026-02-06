vocab=set(input("Enter expected vocabulary: ").split())
docs=[input(f"Document {_+1}: ").split() for _ in range(int(input("Number of documents: ")))]
all_words = set(word for doc in docs for word in doc)
covered = all_words & vocab
percentage = len(covered)/len(vocab)*100
missing = vocab - all_words
print("Coverage %:", percentage)
print("Missing words:", missing)
