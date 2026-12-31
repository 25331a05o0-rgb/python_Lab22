print("25331A05O0")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    maximum = a
elif b > c:
    maximum = b
else:
    maximum = c

if a < b and a < c:
    minimum = a
elif b < c:
    minimum = b
else:
    minimum = c

print("Maximum number:", maximum)
print("Minimum number:", minimum)


'''output
25331A05O0
Enter first number: 5
Enter second number: 6
Enter third number: 7
Maximum number: 7
Minimum number: 5'''
