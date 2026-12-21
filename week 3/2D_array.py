
import numpy as np

# Creating two 2D arrays
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print("First Array:")
print(a)

print("Second Array:")
print(b)

# Addition
print("Addition:")
print(a + b)

# Subtraction
print("Subtraction:")
print(a - b)

# Multiplication
print("Multiplication:")
print(a * b)

# Matrix multiplication
print("Matrix Multiplication:")
print(np.dot(a, b))

# Transpose
print("Transpose:")
print(a.T)

# Indexing
print("Indexing:", a[0, 1])

# Slicing
print("Slicing:")
print(a[0, :])

# Sum of elements
print("Sum:", np.sum(a))

# Shape of array
print("Shape:", a.shape)
'''OUTPUT
25331A05O0
First Array:
[[1 2]
 [3 4]]
Second Array:
[[5 6]
 [7 8]]
Addition:
[[ 6  8]
 [10 12]]
Subtraction:
[[-4 -4]
 [-4 -4]]
Multiplication:
[[ 5 12]
 [21 32]]
Matrix Multiplication:
[[19 22]
 [43 50]]
Transpose:
[[1 3]
 [2 4]]
Indexing: 2
Slicing:
[1 2]
Sum: 10
Shape: (2, 2)
