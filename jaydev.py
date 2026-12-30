import numpy as np
# A=np.array([10,20,30,40])
# print(A.ndim)
# print(A)
# print(np.zeros((4,4)))
# print(np.ones((4,4)))
# print(np.full((4,4),10))
# print(np.arange(1,10,2))
# print(np.linspace(1,10,5))
# print(np.eye(3))
# print(np.random.rand(2,3))
# print(np.random.randint(1,10,size=5))
# a=np.array([[20,50,10,5,2,3,6],[4,9,3,17,15,20,60]])
# print(a)
# print(np.argsort(a))
# print(np.where(a>2))
# print(np.sort(a))
# print(a)
# print(np.sum(a,axis=0))
# print(np.sum(a,axis=1))
# print(np.sqrt(a))
# print(a)
# print(np.sum(a,axis=0))
# print(np.sum(a,axis=1))
# # print(a)
# # b=a.reshape((3,2))
# # print(b)
# print(a.flatten())
# print(a.ravel())

# b=np.array([5,6,7,8])
# b=np.array([5,6,7,8])
# print(np.add(a,b))
# print(np.subtract(a,b))
# print(np.multiply(a,b))
# print(np.divide(a,b))
# print(np.sqrt(a))
# print(np.power(a,3))
# print(np.square(b))
# print(np.power(a,3))
# print(np.square(b))
# a=np.array([1,2,3,4])
# print(np.sum(a))
# print(np.mean(a))
# print(np.median(a))
# print(np.std(a))
# print(np.var(a))
# print(np.min(a))
# print(np.max(a))
# print(np.argmax(a))
# print(np.argmin(a))

# a=np.array([10,20,30,40])
# b=np.array([50,60,70,80])
# c=np.array([[1,2],
#             [4,5]])
# # c = np.array([[1,2],
# #               [4,5]])

# print("Concate:",np.concatenate((a,b)))

# print("hstack function:",np.hstack((a,b)))
# print("vstack function:",np.vstack((a,b)))
# print("split function:",np.split(b,2))
# print("Matrix:",np.dot(a,b))
# print(c)
# print("Transport:\n",c.T)

# print("Matrix:", c)
# print("Shape:", c.shape)
# print("Determinant:", np.linalg.det(c))

# print("Inverse:",np.linalg.inv(c))



a=np.array([1,2,3])
b=10
print(a+b)
np.save("data.xmla",a)
np.load("data.xmla.npy")
np.savetxt("demo.txt",a)
np.loadtxt("demo.txt")
np.savetxt("demo.csv",a)
A=np.array([1,2,3,np.nan,4,5])
print(np.isnan(A))
print(np.mean(A))
print(np.nanmean(A))

B=np.array([10,20,30,np.nan,40,50])
print(np.nan_to_num(B,nan=60))
C=np.nanmean(B)
B[np.isnan(B)]=C
print(B)






