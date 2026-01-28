import numpy as np

list1=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
print(list1)
np.resize(list1,(3,4))
reshape=np.reshape(list1,(1,12))

print(reshape)
print(list1[:,1])
print(list1[1,:])