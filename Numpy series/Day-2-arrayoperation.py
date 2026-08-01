import numpy as np
#indexing
arr=np.array([1,2,3,4,5])
print(arr[0])
print(arr[1])

#slicing
print(arr[1:3])

#Fancy indexing
print(arr[[0,2,4]])

#Boolean masking
print(arr[arr>2])

#element wise operation
print(arr+4)
print(arr*2)
print(arr-2)

#practice
print(arr+[1,2,3,4,5]) #addition
print(arr-4) #subtraction
print(arr*10) #multiplication
print(arr%2) #modulus
print(arr/3) #division
print(arr**2) #square
print(arr**3) #cube
print(arr>=3)#comparison
print(arr>5) #greater than
print(arr<6) #less than