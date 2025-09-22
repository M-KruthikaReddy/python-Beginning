n=int(input("Enter number:"))
total=sum(i for i in range(1,n)if n%i==0)
if n==total:
    print("It is a perfect number.")
else:
    print("It is not a perfect number.")