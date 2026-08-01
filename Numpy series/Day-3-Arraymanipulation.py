import numpy as np

#reshape
arr=np.array([1,2,3,4,5,6])
reshape=arr.reshape(2,3)
print(reshape)

#flatten
print(reshape.flatten())

#Ravel
print(reshape.ravel())

#vstack
a=np.array([1,2,3])
b=np.array([4,5,6])
result=np.vstack((a,b))
print(result)

#hstack
print(np.hstack((a,b)))

 #split
print(np.split(arr,3)) 

#practice
arr1=np.arange(1,17).reshape(4,4) #4*4 matrix
print(arr1)
arr2=arr1.reshape(8,2) #converting into deifferent shapes
print(arr2)
arr3=arr1.reshape()