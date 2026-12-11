#1 - Main Version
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
#Cause merge conflict
#Start of Branch

#16
vec = np.ones((5, 5))
print(vec)
vec = np.pad(vec, pad_width=1, mode='constant', constant_values=0)
print(vec)

#17
print(0 * np.nan)
print(np.nan == np.nan)
print(np.inf > np.nan)
print(np.nan - np.nan)
print(np.nan in set([np.nan])) #Need to come back to it again
print(0.3 == 3 * 0.1) #Something to do with how numbers are stored in binary

#18
vec = np.diag(1 + np.arange(4), k = -1) # k = 0, main diagonal, +ve up, -ve down
print(vec)

#19
vec = np.zeros((8,8), dtype = int)
vec[ 1::2, ::2] = 1 #start:stop:step
vec[ ::2, 1::2] = 1
print(vec)

#20
print(np.unravel_index(99, (6, 7, 8)))

#21
vec = np.tile(np.array([[0, 1], [1, 0]]), (4, 4))
print(vec)

#22 Normalise: mean = 0, std devi = 1
vec = np.random.random((5, 5))
print(vec)
vec = (vec - np.mean(vec)) / np.std(vec)
print(vec)

#23
color = np.dtype([("r", np.ubyte),
                  ("g", np.ubyte),
                  ("b", np.ubyte),
                  ("a", np.ubyte)])
#24
vec0 = np.ones((5,3))
vec = np.ones((3,2))
print(np.dot(vec0, vec))

#25
vec = np.arange(20)
vec[(3 < vec) & (vec < 8)] *= -1 #for value
print(vec)

vec = np.random.random(10)
vec[2:8] *= -1 #for position
print(vec)

#26
#print(sum(range(5),-1))
#from numpy import *
#Imports all NumPy functions directly into the global namespace, silently replacing Python's built-in sum with np.sum(a, axis=None)
#print(sum(range(5),-1))

#27
#Z**Z  #valid, raises a number to it's power
#2 << Z >> 2 #valid, works left to right precedence, element wise operations
#Z <- Z #valid, python reads <- as < followed by a -ve sign, return a boolean list
#1j*Z #valid, 1j is iota
#Z/1/1 #valid, just normal division left to right precedence
#Z<Z>Z # a<b>c is read as (a<b) and (b>c), 'and' doesn't work on arrays

#28
print(np.array(0) / np.array(0))
print(np.array(0) // np.array(0))
print(np.array([np.nan]).astype(int).astype(float))

#29
#Rounding away from zero means positive decimals round up and negative decimals round down
vec = np.random.uniform(-10, 10, 10)
print(vec)
vec = np.sign(vec) * np.ceil(abs(vec))
print(vec)

#30
#If both arrays already contain unique elements, pass assume_unique=True
vec0 = np.random.randint(0, 10, 10)
vec = np.random.randint(0, 10, 10)
common = np.intersect1d(vec0, vec)
print(vec0)
print(vec)
print(common)

#31
# yyyy-mm-dd
defaults = np.seterr(all="ignore")
Z = np.ones(1) / 0  # No RuntimeWarning printed
_ = np.seterr(**defaults)  # Restore original warning behavior

#32
print(np.sqrt(-1) == np.emath.sqrt(-1))

#33
#default utc
yesterday = np.datetime64('today', 'D') - np.timedelta64(1, 'D')
today     = np.datetime64('today', 'D')
tomorrow  = np.datetime64('today', 'D') + np.timedelta64(1, 'D')
print(yesterday, today, tomorrow)


#34
#second day, month, year is exclusive
vec = np.arange('2016-07-01', '2016-08-01', dtype='datetime64[D]')
print(vec)

#35
#out= overwrites existing buffers directly in memory without creating temporary copies
vec0 = np.ones(3) * 1
vec = np.ones(3) * 2
np.add(vec0, vec, out=vec)
np.divide(vec0, 2, out=vec0)
np.negative(vec0, out=vec0)
np.multiply(vec0, vec, out=vec0)
print(vec0)

#36
vec = np.random.uniform(0, 10, 10)
print(vec)
print(vec - vec % 1)
print(np.floor(vec))
print(np.trunc(vec))
print(vec.astype(int)) #converts to integer dtype, others keep float

#37
vec = np.zeros((5, 5))
vec += np.arange(5) #broadcasts 1D row across all 5 rows
print(vec)

#OR

vec = np.tile(np.arange(0, 5), (5, 1))
print(vec)

#38
#np.fromiter builds an array directly from a generator without creating an intermediate list
def generate():
    for x in range(10):
        yield x

vec = np.fromiter(generate(), dtype=float, count=-1)
print(vec)

#39
#11 points with endpoint=False drops 1.0; [1:] drops 0.0, leaving 10 interior values
vec = np.linspace(0, 1, 11, endpoint=False)[1:]
print(vec)

#40
vec = np.random.random(10)
vec.sort() #sorts in-place (np.sort(vec) returns a new sorted copy)
print(vec)