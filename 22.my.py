A=[[1,2],[2,1]]
B=[[1,1],[1,1]]
result=[[0,0],[0,0]]
for i in range (len(A)):
    for j in range (len(A[0])):
        result[i][j]=A[i][j]-B[i][j]
for row in result:
    print(row)