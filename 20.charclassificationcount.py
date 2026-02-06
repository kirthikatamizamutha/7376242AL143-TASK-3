s=input("Enter a string: ")
counts={"alphabets": 0, "digits": 0, "special_characters": 0}
for c in s:
    if c.isalpha():
        counts["alphabets"]+=1
    elif c.isdigit():
        counts["digits"]+=1
    else:
        counts["special_characters"]+=1
print("Character counts:", counts)
