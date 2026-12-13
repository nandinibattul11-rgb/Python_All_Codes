import numpy as np
a=np.array([
 [1,2],
 [3,4]
])
b=np.array([
 [2,3],
 [4,5]
])
print(a * b) # element-wise multiplication
print(a @ b)#matrix multiplication

#Transpose
print("Transpose is:")
print(a.T)