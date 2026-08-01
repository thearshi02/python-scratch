import numpy as np

#Array vs List
my_list=[1,2,3,4,5]
my_arr=np.array([1,2,3,4,5])
print(my_list,type(my_list))
print(my_arr,type(my_arr))

#creating arrays
a=np.array([1,2,3,4,5])
b=np.arange(1,20,2)
c=np.linspace(0,100,11)
print(a)
print(b)
print(c)

#Shape,Size,Dimension
arr1=np.array([[1,2,3],[4,5,6]])
print(arr1.shape)
print(arr1.size)
print(arr1.ndim)

#Practice
arr2=np.array([1,2,3,4]) #1d
arr3=np.array([[1,2,3],[4,5,6]]) #2d
arr4=np.array([[[1,2],[3,4]],[[5,6],[7,8]]]) #3d 
arr5=np.zeros((2,3)) #zero matrix
arr6=np.ones((3,4)) #ones matriz
arr7=np.eye(4) #identity matrix
arr8=np.arange(1,8,3)
arr9=np.linspace(1,100,6) 
arr10=np.full((3,4),100) #full array
arr11=np.random.randint(1,100,(3,3)) #random array
print(arr2)
print(arr3)
print(arr4)
print(arr5)
print(arr6)
print(arr7)
print(arr8)
print(arr9)
print(arr10)
print(arr11)

