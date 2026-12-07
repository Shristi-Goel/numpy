from matplotlib.pyplot import axis
import numpy as np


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


# np.append() -> Appends values to the end of an array
a=np.append(a,1500)
print("Appended a: ",a, "\n")

b=np.append(b,np.random.random((b.shape[0],1)),axis=1)
print("Appended b: ",b,"\n")



# np.concatenate -> Joins a sequence of arrays along an existing axis.
c=np.arange(1,7).reshape(2,3)
print("c : ",c,"\n")
d=np.arange(7,13).reshape(2,3)
print("d : ",d,"\n")
print(np.concatenate((c,d),axis=0)) # By rows
print("\n")
print(np.concatenate((c,d),axis=1)) # By Columns


# np.unique() -> Returns the sorted unique elements of an array
e=np.array([1,1,1,2,2,3,2,1,3,4,2,5,6,3,5,4,3,2,1,44,5,5,4,9,6,7,8,8,7,6,5,0])
print("e: ",e,"\n")
print("Unique elements of e : ",np.unique(e),"\n")


# np.expand_dims() -> Expands the shape of an array
f=np.random.randint(1,100,10)
print("f: ",f,"\n")
print("Shape of f: ",f.shape)
f=np.expand_dims(f,axis=0)
print("Expanded f: ",f,"\n")
print("Shape of f: ",f.shape)


# np.where() -> Returns the indices of elements that satisfy a condition
g=np.random.randint(1,100,10)
print(g)

print("g greater than 55 indices : ",np.where(g>55),"\n")
print("g less than 35 indices :",np.where(g<35),"\n")

# replace all values lessser than 50 with zero
#np.where(condition,true,false)
print("Replacing the values less than 50 with 0: ",np.where(g>50,g,0))

print("Even values in g are : ",np.where(g%2==0,g,0))


# np.argmax() ->return position of maximum elements in a particular array 
print("The maximum value in g array in",np.argmax(g),"position  ")

# np.argmin() -> return position of minimum elements in a particular array
print("The minimum value in g array in",np.argmin(g),"position")


# np.cumsum() -> return cumulative sum of elements in a particular array
print("The cumulative sum of the array g is :",np.cumsum(g)," \n")

# np.cumprod() -> return cumulative product of elements in a particular array
print("The cumulative product of the elements in the array g is :",np.cumprod(g),"\n")


# np.percentile() -> return the nth percentile of the array elements
print("The 50th percentile of the array g is :",np.percentile(g,50),"\n")

# np.median() -> return the median of the array element
print("The median of the array g is :",np.median(g),"\n")

# np.histogram
print("The histogram of the array g is :",np.histogram(g,bins=[10,20,30,40,50,60,70,80,90,100]),"\n")

# np.corrcoef -> tells the relation btw two quantities
salary=np.array([20000,35000,10000,45000,15000])
experience=np.array([4,1,1,3,1])
print("The correraltion btw salary and experience is:",np.corrcoef(salary,experience))

# np.isin -> checks multiple elements in the array is there or not
a=np.random.randint(1,101,10)
print(a)
items=[10,20,30,40,50,60,70,80,90,100]
print(items)
print("Checking items in the array a is :",np.isin(a,items))

# np.flip -> reverse the order of array along the specified axis
print(np.flip(a))

