scores = [tuple(input("Enter name score: ").split()) for _ in range(int(input("Number of students: ")))]
scores = [(name,int(score)) for name,score in scores]
scores.sort(key=lambda x: x[1], reverse=True)
ranks = []
rank = 1
for i in range(len(scores)):
    if i>0 and scores[i][1]==scores[i-1][1]:
        ranks.append(ranks[-1])
    else:
        ranks.append(rank)
    rank += 1
for i in range(len(scores)):
    print(f"{scores[i][0]} - Rank {ranks[i]}")
