names=input().split()
marks=list(map(int, input().split()))
students=list(zip(names, marks))
students.sort(key=lambda x: x[1], reverse=True)
ranks=[]
rank=1
for i in range(len(students)):
    if i>0 and students[i][1]==students[i-1][1]:
        ranks.append(ranks[-1])
    else:
        ranks.append(rank)
    rank+=1
for i in range(len(students)):
    print(f"{students[i][0]} - Rank {ranks[i]}")
