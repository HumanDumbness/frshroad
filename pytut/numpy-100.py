#1
import numpy as np

#2
print(np.__version__)
#np.show_config()

#3
vec0 = np.zeros(10)
print(vec0)

#4
print(vec0.nbytes)

#5
# python3 -c "import numpy; numpy.info(numpy.add)"

#6
vec0[4] = 1
print(vec0)

#7
vec = np.arange(10,50)
print(vec)

#8
vec = vec[::-1]
print(vec)

#9
vec = np.arange(9).reshape(3,3)
print(vec)

#10
vec = np.nonzero([1, 2, 0, 0, 4, 0]) #Returns a tuple of 1D index arrays
print(vec)

#11
vec = np.eye(3)
print(vec)

#12
vec = np.random.random((3, 3, 3))
print(vec)

#13
vec = np.random.random((10,10))
print(vec)
print(vec.min())
print(vec.max())

#14
vec = np.random.random((30,))
print(vec)
print(vec.mean())

#15
vec = np.ones((10, 10))
vec[1:-1, 1:-1] = 0
print(vec)

#OR

vec = np.zeros((10, 10))
vec[0, :] = vec[-1, :] = vec[:, 0] = vec[:, -1] = 1
print(vec)

#End of Main