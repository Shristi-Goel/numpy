import numpy as np
### ADVANCED INDEXING 
## NORMAL INDEXING AND SLICING 
"""a= np.arange(24).reshape(6,4)
print(a)
print(a[3::,1:3])

## Fancy INDEXING 
print(a[[0,2,4]]) # Specific rows printing in a numpy array
print(a[:,[0,2,3]]) # Specific columns printing in a numpy array
"""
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
