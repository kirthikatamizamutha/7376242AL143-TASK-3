
rows=int(input("Enter number of rows: "))
cols=int(input("Enter number of columns: "))
matrix=[]
print("Enter the elements row-wise:")
for i in range(rows):
    row=[]
    for j in range(cols):
        row.append(int(input()))
    matrix.append(row)
for i in range(rows):
    max=matrix[i][0]
    for j in range(cols):
        if matrix[i][j] > max:
            max=matrix[i][j]
    print("Maximum of row", i+1, "is:", max)
