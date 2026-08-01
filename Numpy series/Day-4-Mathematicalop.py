import numpy as np
 #adddition
a=np.array([1,2,3,4,5])
b=np.array([6,7,8,9,10])
addition=np.add(a,b) 
print(addition)

#subtraction
sub=np.subtract(b,a)
print(sub)

#multiplication
mul=np.multiply(a,b)
print(mul)

#divide
print(np.divide(b,a))

#square
print(np.square(a))
print(np.square(b))

#squareroot
print(np.sqrt(a))
print(np.sqrt(b))

#ABsolute vallue
print(np.abs(a))

#aggregation function
#sum
marks=np.array([78,45,87,43,76])
print(np.sum(marks))

#mean(Average)
print(np.mean(marks))

#Maximum
print(np.max(marks))

#mininum
print(np.min(marks))

#Standard Deviation
print(np.std(marks))

#Median
print(np.median(marks))

#Axis-based Operation
arr=np.array([[1,2,3],[4,5,6]])
#sum column wise(axis=0)
print(np.sum(arr, axis=0))

#sum row wise(axis=1)
print(np.sum(arr, axis=1))

#mean along axis
print(np.mean(arr, axis=0))
print(np.mean(arr, axis=1))

#broadcasting
print(arr+5)
print(arr-10)