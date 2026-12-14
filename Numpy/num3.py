#Create two dimensional array
import numpy as np
marks=np.array([
 [34,26,36,87],
 [78,56,38,97],
 [25,84,83,91],
 [27,98,13,33]
])
print(marks)

print("Dimensions:",marks.ndim)
print("Rows and cols: ",marks.shape)
print("Total Elements:",marks.size)
print("Array Type:",marks.dtype)