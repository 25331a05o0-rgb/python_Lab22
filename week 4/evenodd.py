print("25331A05O0")
n = int(input("Enter the range: "))
even = 0
odd = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1
print("Count of even numbers:", even)
print("Count of odd numbers:", odd)

'''output
Enter the range: 10
Count of even numbers: 5
Count of odd numbers: 5'''
