n=int(input("Enter size of square matrix: "))
matrix=[]
for _ in range(n):
    row=list(map(int, input().split()))
    matrix.append(row)

primary=sum(matrix[i][i] for i in range(n))
secondary=sum(matrix[i][n-1-i] for i in range(n))

print("Primary diagonal sum:", primary)
print("Secondary diagonal sum:", secondary)
