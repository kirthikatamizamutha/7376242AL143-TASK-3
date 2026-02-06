import string
sentence = input("Enter a sentence: ").lower()
is_pangram = set(string.ascii_lowercase).issubset(set(sentence))
print("Is pangram:", is_pangram)
