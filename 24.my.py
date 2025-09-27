A=[[1,2,3],
   [2,1,3],
   [3,2,1]]
n=len(A)
print("Primary diagonal:")
for i in range(n):
    print(A[i][i],end=" ")
print("\nSecondary diagonal:")
for i in range(n):
    print(A[i][n-i-1],end=" ")