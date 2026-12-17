# Creating tuples 

# empty 

T1 = () 

print(T1) 

# create a tuple with a single item 

t2 = (1, ) 

print(type(t2)) 

print(t2) 

# homogenous 

t3 = (1, 2, 3, 4) 

print(t3) 

# hetrogenous 

t4 = (1, 2.5, True, [1, 2, 3]) 

print(t4) 


# tuple inside tuple 

t5 = (1, 2, 3, (4, 5, 6)) 

print(t5) 


# using type conversion 

t6 = tuple('hello') 

print(t6)  


# accesing item from tuple 

numbers = (1, 2, 3, 4) 

# indexing 
# positive
print(numbers[0]) 
print(t5[3][1]) 

# negative 
print(numbers[-1])  

# Slicing 

print(numbers[0:4]) 

print(numbers[:]) 

print(numbers[::-1]) 

print(numbers[::2]) 


# numbers[0] = 100  --> tuple is immutable 





