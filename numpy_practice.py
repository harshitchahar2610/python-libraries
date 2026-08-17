import numpy as np
import time
arr = np.array([1,2,3,4,5])
print(arr, type(arr))
size=1000_000

#python_list
py_list = list(range(size))
start = time.time()
sq_list = [x**2 for x in py_list]
end = time.time()
print(f"python list time = {end-start} seconds")

#numpy arrays
np_arr = np.array(py_list)
start = time.time()
sq_array = np_arr ** 2
end = time.time()
print(f"numpy array time ={end-start} seconds")

import sys
print(f"python list size = {sys.getsizeof(py_list)* len(py_list)} bytes")

print(f"numpy array size = {np_arr.nbytes} bytes")

 #create - from lists
arr = np.array([1,2,3,4,5])
print(arr, type(arr), arr.shape)

arr2 = np.array([1,2,3,4,5])
print(arr2, type(arr2), arr2.shape)

arr2D = np.array([[1,2,3],[4,5,6], [7,8,9],[10,11,12]])
print(arr2D, arr2D.shape)

#create
arr1 = np.zeros((2,3), dtype="int64") #prefill
print(arr1,arr1.shape)
arr2 = np.ones((5,)) 
print(arr2,arr2.shape)
arr3= np.full((3,4) , 100) 
print(arr3,arr3.shape)
arr4 = np.eye(3) #identity matrix
print(arr4,arr4.shape)
arr5 = np.arange(1,11,2)
print(arr5, arr5.shape)

arr6 = np.linspace(1,100,4) # evenly spaced array
print(arr6, arr6.shape)

#properties
arr = np.array([[1,2,3], [4,5,6], [7,8,9]])
print(arr.shape)#dimensions = m x n
print(arr.size) # tot element
print(arr.dtype)
print(arr.ndim)

float_arr = arr.astype(np.float64)
print(float_arr, float_arr.dtype)

#operations on arrays

arr = np.array([[1,2,3], [4,5,6]])
print(arr, arr.shape)

reshaped=arr.reshape((3,2))
print(reshaped, reshaped.shape)

flattened = arr.flatten()
print(flattened, flattened.shape)

#Indexing
arr=np.array([[1,2,3], [4,5,6]])
print(arr[0][2])

# #Fancy indexing
arr1=np.array([1,2,3,4,5])
idx = [0,1,3]
print(arr1[idx])

#boolean indexing
arr2 = np.array([1,2,3,4])
print(arr2[arr2 > 2])
print(arr2[arr2 %2])
print(arr2[arr2 %2 == 0])

#slicing
arr = np.array([1,2,3,4])

print(arr[1:4]) #[start, end, step]
print(arr[1:])
print(arr[:4])
print(arr[::2])