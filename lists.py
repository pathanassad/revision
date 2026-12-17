a = 2 

print(id(a)) 

lst = [1, 2, 3] 

print(id(lst)) 
print(id(lst[0])) 

print(id(lst[1])) 

print(id(1)) 
print(id(2)) 

# creating a list 
# empty list 
empty_list  = [] 

# 1D 

list1 = [1, 2, 3] 

# 2D 

two_d_list = [[1, 2, 3], [4, 5, 6]]

# 3D 

three_d_list  = [[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]]


# type conversion 

print(list('hello'))  

# accessing list elements 

# indexing positive and negative 

numbers = [1, 2, 3, 4, 5] 

print(numbers[0]) 
print(numbers[-1])  

print(two_d_list[0][2]) 

print(three_d_list[1][1][1]) 
print(three_d_list[-1][1][1])




# slicing 

print(numbers[0:3]) 

print(numbers[3:]) 

print(numbers[::-1]) 

print(numbers[0::2]) 



# adding elements to a list 

names = ['Asad', 'Ali', 'Ahmed'] 

# append 

names.append('Adeel') 

print(names) 

# extend 

names.extend(['Ahsan', 'Aqib']) 

print(names) 

# insert 

names.insert(2, 'Ammar')

print(names) 


# editing elements in a list

integers = [1, 2, 3, 4, 5] 

# indexing

integers[-1] = 500 

print(integers) 

# slicing
integers[0:4] = [100, 200, 300, 400] 


print(integers) 

# Deleting elements from a list 
# del
print(integers) 

# del integers 
# indexing
del integers[-1] 

# slicing
del integers[1:4] 


print(integers) 

# remove 
integers.remove(100) 

print(integers) 

# pop

cities = ['Pune', 'Mumbai', 'Delhi', 'Bangalore'] 

cities.pop(1) 
cities.pop() 


print(cities) 

# clear 

cities.clear() 

print(cities) 

# operations on list 

# arthmetic operations --> (+, *)

usa = ['New York', 'Los Angeles', 'Chicago']

uk = ['London', 'Manchester', 'Liverpool'] 

codes = [1, 2, 3]

# concatenation/merge


print(usa + uk) 

print(codes*3) 


# membership operator --> (in, not in)

codes_2d = [1, 2, 3, [4, 5, 6]]
print(4 in codes) 
print(1 in codes)


print(4 in codes_2d)


# loops 

for i in codes:
    print(i) 



# addtional methods

L = [1, 2, 3, 4, 5] 


print(len(L)) 

print(min(L)) 

print(max(L)) 

print(sorted(L)) 

print(sorted(L, reverse = True)) 


# count 

print(L.count(3))

# index 

print(L.index(3)) 

# reverse 

L.reverse() # permanently reverses the list

print(L) 


# sort

L.sort() # permanently sorts the list

print(L) 


# copy --> shallow copy

backup = L.copy() 

print(id(L)) 
print(id(backup)) 


# list comprehension 

numerics = [i for i in range(1, 11)]

print(numerics) 

vectors = [2, 3, 4]


new_vectors = [i*-3 for i in vectors] 

print(new_vectors) 


maths = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 


squares = [i**2 for i in maths] 


print(squares)


divisible = [i for i in range(1, 51) if i%5 == 0]

print(divisible) 


languages = ['java', 'python', 'php', 'c', 'javascript'] 

find_lang = [i for i in languages if i.startswith('p')]

print(find_lang) 


# nested if 

basket = ['apple', 'guava', 'cherry', 'banana'] 

my_fruits = ['apple', 'kiwi', 'grapes', 'banana']


fruit = [fruit for fruit in my_fruits if fruit in basket if fruit.startswith('a')] 


print(fruit) 


# nested list 

matrix  = [[i*j for i in range(1, 4)] for j in range(1, 4)] 


print(matrix) 


L1 = [1, 2, 3, 4]
L2 = [5, 6, 7, 8]


cartesian = [i*j for i in L1 for j in L2] 

print(cartesian)


# 2 ways to traverse a list 

# itemwise 
for i in my_fruits:
    print(i) 


# indexwise 

for i in range(0, len(my_fruits)):
    print(my_fruits[i]) 

# zip 

# print(list(zip(L1, L2))) 

pairs = [i+j for i, j in zip(L1, L2)] 

print(pairs) 


#  everthing is object in python 
# python list can store any kind of object


something = [1, 2, print, type, input] 


print(something)



# create 2 lists from a given list where 
# 1st list will contain all the odd numbers from the original list and 2nd one will contain
# all the even numbers 


intake = [1, 2, 3, 4, 5] 

even = [number for number in intake if number%2 == 0] 

odd = [number for number in intake if number%2 != 0] 


print(even)
print(odd) 


names = ['Asad', 'James', 'Oggy']
ys = [i for i in names if i.startswith('A')] 

print(ys) 


