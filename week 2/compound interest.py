print("25331A05O0")
p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest: "))
t = float(input("Enter time in years: "))

a = p * (1 + r / 100) ** t
ci = a - p

print("Compound Interest =", ci)

'''output
25331A05O0
Enter principal amount: 2000
Enter rate of interest: 5
Enter time in years: 2
Compound Interest = 205.0'''
