import numpy as np

numbers = np.array([10,20,30,40,50,60])
print(numbers[3])
print(numbers[-1])
print(numbers[-2])

n = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])

print(n[1,1])
print(n[0])
print(n[0:2,0:2])
print("2D:",n[:,2:])
print("1D:", n[:,2])