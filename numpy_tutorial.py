import numpy as np

def intro():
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

def fill():
    # Create array of 5 zeros
    arr = np.zeros(5)
    print(arr)

    # 2 rows and 3 columns of zeros
    arr = np.zeros((2, 3))
    print(arr)

    # change the data type (default is a float)
    arr = np.zeros(5, dtype=int)
    print(arr)

    # fill with ones
    arr = np.ones((2, 3))
    print(arr)

    # set every value to any value
    arr = np.full((2,3), 5)
    print(arr)

    # Create a new array with the same shape and data type
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    newarr = np.zeros_like(arr)
    print(newarr)

def ranges():
    # 0-4, end value not included
    arr = np.arange(5)
    print(arr)

    # 10-14
    arr = np.arange(10, 15)
    print(arr)

    # 3rd argument is increments / steps
    arr = np.arange(0, 20, 5)
    print(arr)

    # counts down
    arr = np.arange(5, 0, -1)
    print(arr)

    # increments of 0.25
    arr = np.arange(0, 1, 0.25)
    print(arr)

    # create 5 evenly spaced values from 0 to 10
    arr = np.linspace(0, 10, 5)
    print(arr)

    # leave out 10
    arr = np.linspace(0, 10, 5, endpoint=False)
    print(arr)

    # 2-D array
    arr = np.arange(6).reshape(2, 3)
    print(arr)

def indexing():
    # print first element in array
    arr = np.array([1, 2, 3, 4])
    print(arr[0])

    # print second element in array
    print(arr[1])

    # print the sum of two elements
    print(arr[2] + arr[3])

    # access element from 2-D array
    arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
    print('2nd element on 1st row: ', arr[0, 1])
    print('5th element on 2nd row: ', arr[1, 4])

    # access element from 3-D array
    arr = np.array([[[1,2,3], [4,5,6]], [7,8,9], [10,11,12]])
    print(arr[0,1,2])

    # print last element from the 2nd dim
    arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
    print('Last element from 2nd dim: ', arr[1,-1])

def slicing():
    # print a slice of an array; includes the starting index, not the end index
    arr = np.array([1, 2, 3, 4, 5, 6, 7])
    print(arr[1:5])

    # from index 4 to the end
    print(arr[4:])

    # from the start to index 4, not included
    print(arr[:4])

    # from 3 from the end to 1 from the end of the array
    print(arr[-3:-1])

    # every other element from index 1 to 5
    print(arr[1:5:2])

    # every other element from the entire array
    print(arr[::2])

    # slicing a 2-D array
    arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
    print(arr[1, 1:4])

    # return the element at index 2 for both rows
    print(arr[0:2, 2])

    # return columns 1-4 for both rows; returns a 2-D array
    print(arr[0:2, 1:4])

def types():
    # default python data types: string, integer, float, boolean, complex (1.0 + 2.0j)
    # numpy data types: i (integer), b (boolean), u (unsigned int), f (float), c (complex float)
    #   m (timedelta), M (datetime), O (object), S (string), U (unicode string), V (fixed chunk of memory for other)
    
    # gets data type
    arr = np.array([1, 2, 3, 4])
    print(arr.dtype)

    # with strings
    arr = np.array(['apple', 'banana', 'cherry'])
    print(arr.dtype)

    # insert element into index
    arr[0] = 'pineapple'
    print(arr)

    # mixed data types; integers become floats
    arr = np.array([1, 2.5, 3])
    print(arr)
    print(arr.dtype)

    # numbers become strings
    arr = np.array([1, 'apple', 2.5])
    print(arr)

    # make data type string
    arr = np.array([1, 2, 3, 4], dtype="S")
    print(arr)
    print(arr.dtype)

    # define size
    arr = np.array([1, 2, 3, 4], dtype='i4')
    print(arr)
    print(arr.dtype)

    # error will be raised if value can't be converted (e.g. string can't become int)
    # arr = np.array(['a', '2', '3'], dtype='i')

    # convert data type
    arr = np.array([1.1, 2.1, 3.1])
    newarr = arr.astype('i')
    print(newarr)
    print(newarr.dtype)

    # can use default python types or numpy data types
    newarr = arr.astype(int)
    print(newarr)
    print(newarr.dtype)

    # Convert integers to booleans
    arr = np.array([1, 0, 3])
    newarr = arr.astype(bool)
    print(newarr)
    print(newarr.dtype)

def copy():
    # Create a copy of an array
    arr = np.array([1, 2, 3, 4, 5])
    x = arr.copy()
    arr[0] = 42
    print(arr)
    print(x)

    # What is the point of a view?
    arr = np.array([1, 2, 3, 4, 5])
    x = arr.view()
    x[0] = 31
    print(arr)
    print(x)

    # base returns the owner, returns none if the array owns the data
    arr = np.array([1, 2, 3, 4, 5])
    x = arr.copy()
    y = arr.view()
    print(x.base)
    print(y.base)

def shape():
    # Prints a tuple representing the dimensions of the array
    arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
    print(arr.shape)

    arr = np.array([1, 2, 3, 4], ndmin = 5)
    print(arr)
    print('shape of array: ', arr.shape)

def reshape():
    # adding or removing dimensions or changing the number of elements in each dimension
    arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    newarr = arr.reshape(4, 3)
    print(newarr)

    # 2 x 3 matrix each with two elements
    newarr = arr.reshape(2, 3, 2)
    print(newarr)

    # Can reshape as long as the number of elements are the same
    # reshaping to a size not equal will raise an error

    # a reshaped array is a view, not a copy
    arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])
    print(arr.reshape(2, 4).base)

    # you are allowed to pass -1 for one dimension if you don't know the size and it will auto calculate
    newarr = arr.reshape(2, 2, -1)
    print(newarr)

    # use reshape(-1) to flatten the array or make it 1-D
    newarr = newarr.reshape(-1)
    print(newarr)

    # can also use ravel, rot90, flip, fliplr, flipud

def transpose():
    # swapping rows and columns
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    # arrays have the T property, which is the transposed version of the array
    print (arr.T)

    # the transpose function does the same thing kinda
    print(np.transpose(arr))

    # reverses the shape
    print(arr.shape)
    print(arr.T.shape)

    # transposing a 1-D array does nothing
    arr = np.array([1, 2, 3])
    print(arr.T)

    # need to reshape if wanting to turn a single row into a column
    print(arr.reshape(-1, 1))

    # transposing returns a view
    arr = np.array([[1, 2], [3, 4]])
    t = arr.T
    t[0, 1] = 99
    print(arr)

    # swapaxes function is for more than 2 dimensions and swaps two of them
    arr = np.zeros((2, 3, 4))
    newarr = np.swapaxes(arr, 0, 2)
    print(newarr.shape)

reshape()