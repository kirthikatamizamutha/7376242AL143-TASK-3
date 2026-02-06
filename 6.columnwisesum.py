rows=int(input("Enter number of rows: "))
matrix=[list(map(int, input(f"Enter row {i+1} elements separated by space: ").split())) for i in range(rows)]
cols=len(matrix[0])
col_sums=[sum(matrix[i][j] for i in range(rows)) for j in range(cols)]

print("Column-wise sums:", col_sums)
