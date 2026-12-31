print("25331A05O0")
base = int(input("Enter the base number: "))
exponent = int(input("Enter the exponent: "))
power = 1
for i in range(exponent):
    power = power * base
print("Power of the number is:", power)
