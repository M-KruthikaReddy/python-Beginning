P=float(input("Enter principal:"))
R=float(input("Enter rate of intrest:"))
T=float(input("Enter time (in years):"))
A=P*(1+R/100)**T
CI=A-P
print("Compound Intrest:",CI)