import numpy as np

list=np.array([10,20,30,"sd",True])
print(list[-12])

l1=np.array([10,20,30])
l2=np.array([10,20,30])
l3=l1+l2
print(l3)
print(np.sum(l1))
print(20 in l1)
print(np.where(l1==20))
print(l1[1:3])

