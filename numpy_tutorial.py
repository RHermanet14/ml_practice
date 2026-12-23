import numpy as np

def lesson1():
    print(np.__version__)

    # 1-D array or uni-dimensional
    arr = np.array([1,2,3,4,5])
    print(arr)

    print(type(arr))
    arr = np.array((5,4,3,2,1))
    print(arr)

    # 0-D array or Scalar / element
    arr = np.array(10)
    print(arr)

    # 2-D array or matrix (use numpy.linalg for matrix math)
    arr = np.array([[1,2,3], [4,5,6]])
    print(arr)

    # 3-D array or 3rd order tensor
    arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
    print(arr)
    # Print number of dimensions the array has
    print(arr.ndim)

    # Set the numnber of dimensions an array has
    arr = np.array([1, 2, 3, 4], ndim = 5)

def lesson2():
    # Create array of 5 zeros
    arr = np.zeros(5)
    print(arr)

    # 2 rows and 3 columns of zeros
    arr = np.zeros((2, 3))
    print(arr)

lesson2()