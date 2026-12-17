import numpy as np

# n = np.array([10,20,30,40,50])

# print(n+5)
# print(n>25)
# print(np.sum(n))
# print(np.mean(n))
# print(np.max(n))
# print(np.min(n))
# print(np.std(n))


# A = np.array([10,20,30])
# B = np.array([2,4,6])

# print(A+B)
# print(A-B)
# print(A*B)
# print(A/B)

# numbers = np.array([
#     [10,20,30],
#     [40,50,60]
# ])

# num = np.array([1,2,3])

# print(numbers + num)

marks = np.array([45,65,75,85,95])

print("Total marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
print("Standard Deviation:", np.std(marks))
print("Marks >= 75", marks >= 75)
