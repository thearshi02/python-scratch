import numpy as np

#random module
print(np.random.rand(3)) #from 0 to 1
print(np.random.randint(1,10,5)) # 5 elements from 1to 10
print(np.random.normal(50,10,5)) #have 5 elements having 50 as mean and 10 as standard deviation

#sorting
arr=np.array([4,7,3,2,9,0,10,45,30])
print(np.sort(arr))

#unique values and counts
arr2=np.array([1,2,2,3,3,3,4,4,5])
print(np.unique(arr2))
#count frequency
unique,count=np.unique(arr2,return_counts=True)
print(unique)
print(count)

#Linear Algebra Basics
a=np.array([1,2,3])
b=np.array([4,5,6])
print(np.dot(a,b)) #give dot product

#matrix Multiplication
c=np.array([[1,2],[3,4]])
d=np.array([[5,6],[7,8]])
print(np.matmul(c,d))



