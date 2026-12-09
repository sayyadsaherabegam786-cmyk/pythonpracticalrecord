# Program to calculate Compound Interest
p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest: "))
t = float(input("Enter time in years: "))
a = p * (1 + r / 100) ** t
ci = a - p
print("Compound Interest:", ci)
print("Total Amount:", a)
