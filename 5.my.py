n=int(input("Enter number:"))
power=len(str(n))
total=sum(int(d)**power for d in str(n))
if n==total:
    print(n,"is Armstrong number")
else:
    print(n,"is not a Armstrong number")
