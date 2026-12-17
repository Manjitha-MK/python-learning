import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print("Original array:", numbers)

n = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("2D array:\n", n)
print("Shape of 2D array:", n.shape)
print("Number of dimensions of 2D array:", n.ndim)
print("Size of 2D array:", n.size)
print("Data type of 2D array:", n.dtype)

# n2 = np.array([
#     [[1, 2], [3, 4]],
#     [[5, 6], [7, 8]]
# ])
# print("3D array:\n", n2)
print(np.zeros(5))
print(np.ones(5))
print(np.arange(1,20,4))
print(np.linspace(0,100,7))
