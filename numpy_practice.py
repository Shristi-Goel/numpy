import numpy as np
"""
### ADVANCED INDEXING 
## NORMAL INDEXING AND SLICING 
a= np.arange(24).reshape(6,4)
print(a)
print(a[3::,1:3])

## Fancy INDEXING 
print(a[[0,2,4]]) # Specific rows printing in a numpy array
print(a[:,[0,2,3]]) # Specific columns printing in a numpy array

### BOOLEAN INDEXING
arr=np.random.randint(1,100,24).reshape(6,4)
print(arr)
# find all numbers greater than 50
print(arr>50)
print(arr[arr>50])

# find out even numbers
print(arr%2==0)
print(arr[arr%2==0])

#find out the numbers greater than 50 and even numbers
print((arr>50)&(arr%2==0))
print(arr[(arr%2==0)&(arr>50)])

# find all numbers not divisible by 7
print(arr[arr%7!=0])

### BROADCASTING
## Describes how NumPy treat arrays with different shapes during arithmetic operations. The smaller array is "broadcast" across the larger array so that they have compatible shapes.
# same shape
a=np.arange(1,7).reshape(2,3)
b=np.arange(7,13).reshape(2,3)
print(a)
print('\n')
print(b)
print("\n")
print(a+b)

# different shape
c=np.arange(1,7).reshape(2,3)
d=np.arange(7,10).reshape(1,3)
print(c)
print("\n")
print(d)
print("\n")
print(c+d)


### Working with mathematical formulas

a=np.arange(1,10)


# sigmoid function
def sigmoid(array):
    return 1/(1+np.exp(-(array)))
print(sigmoid(a))


# mean squared error
actual=np.random.randint(1,50,25)
predicted=np.random.randint(1,50,25)
print("\n")
print(actual)

print("\n")
print(predicted)

def mse(actual,predicted):
    return np.mean((actual-predicted)**2)

ans=mse(actual,predicted)
print("Mean Square Error: ",ans)


# Binary Cross Entropy
y=np.random.randint(0,2,10)
p=np.random.uniform(0.01,0.99,10)
print("\n")
print("Actual labels: ",y)

print("\n")
print("Predicted labels: ",p)

def bce(y,p):
    return -np.mean((y*np.log(p))+((1-y)*np.log(1-p)))

ans=bce(y,p)
print("\n")
print("Binary Cross Entropy: ",ans)
print("\n")


### Working with missing values
## working with missing values -> np.nan
a=np.array([1,2,3,4,np.nan,6])
print("\n",a)
print("\n")
print(np.isnan(a))
print(a[~np.isnan(a)])



### Plotting Graphs
## Plotting a 2D plot
# x=y

import matplotlib.pyplot as plt

x=np.linspace(-10,10,100)
y=x
plt.plot(x,y)
plt.show()

# y = x^2
x=np.linspace(-100,100,100)
y=x**2
plt.plot(x,y)
plt.show()

# y=sin(x)
x=np.linspace(-10,10,100)
y=np.sin(x)

plt.plot(x,y)
plt.show()

# y = xlog(x)
x=np.linspace(-10,10,100)
y=x*np.log(x)
plt.plot(x,y)
plt.show()

# sigmoid
x=np.linspace(-10,10,100)
y=1/(1+np.exp(-x))
plt.plot(x,y)
plt.show()
"""

### NumPy Functions
# np.sort() -> Sorts the array in ascending order
a=np.random.randint(1,100,15)
print("a: ", a, "\n")

b=np.random.randint(1,100,24).reshape(6,4)
print("b: ", b, "\n")

print("Sorted a by ascending order: ",np.sort(a), "\n") # ascending order
print("Sorted a by descending order: ",np.sort(a)[::-1],"\n") # descending order
print("Sorted b by Rowwise : ",np.sort(b), "\n") # rowwise sorting
print("Sorted b by Columnwise : ",np.sort(b,axis=0), "\n") # columnwise sorting

