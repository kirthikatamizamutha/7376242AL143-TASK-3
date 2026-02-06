rows=int(input("Enter number of rows: "))
matrix=[]
for _ in range(rows):
    row=list(map(int, input("Enter row elements: ").split()))
    matrix.append(row)
unique_rows=all(len(row)==len(set(row)) for row in matrix)
print("Each row has unique elements:", unique_rows)
