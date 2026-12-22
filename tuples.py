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

# editing 

# numbers[0] = 100  --> tuple is immutable 

# adding  -->  adding is not possible in tuple either as it is immutable 

# Deletion 

names = ('Asad', 'Sanobar') 

# del names 

print(names) 


# operations 

# + and * 
cities = ('Pune', 'Ahmednagar') 

new  = ('Aurangabad', 'Jalgaon') 

print(cities + new) 

print(cities*3) 




# membership 

print('Pune' in cities) 

# iteration 

for city in cities:
    print(city) 


# functions 
print('***************')
print(len(cities)) 
print(min(t3)) 
print(max(t3)) 
print(sum(t3)) 

print(sorted(t3)) 
print(sorted(t3,reverse=True)) 


# count 


print(cities.count('Pune')) 

# index --> if multiple items it gives the index of first item.

print(cities.index('Ahmednagar'))


# tuples are faster than list 

# tuple unpacking 

a, b, c = (1, 2, 3) 

print(a, b, c) 


# swapping 

x = 1
y = 2 

x, y = y, x 

print(x, y) 

a, b, *others = (1, 2, 3, 4) 

print(a, b) 

print(others) 


# zipping 

nbrs1 = (1 ,2 ,3, 4) 
nbrs2 = (5, 6, 7, 8) 

print(tuple(zip(nbrs1, nbrs2))) 

print(list(zip(nbrs1, nbrs2))) 

# this creates generator expression 

evens = (number for number in nbrs1 if number%2 == 0)
print(list(evens)) 

