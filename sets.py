# Creating Sets --> Mutable 

# empty 

s = set() 

print(s)
print(type(s))  



# 1D 

s1  = {1, 2, 3} 

print(s1) 

# you cannot have set inside set --> because set can have immutable data types 

# homo and hetro 

s2 = {1, 2, 'hello'} 
s3 = {1, 'hello', 4.5, (1, 2, 3)}
print(s2) 
print(s3) 

# using type conversion 

s4 = set([1, 2, 3]) 
s5 = set((1, 2, 3))
print(s4) 
print(s5) 

# duplicates not allowed

numbers = {1, 1, 2, 3, 3} 

print(numbers) 

# set cannot have mutable items 

# s6 = {1, 2, [3, 4]} --> this is invalid set can't have mutable data types 

# print(s6)  



nbrs1 = {1, 2} 

nbrs2 = {2, 1} 


print(nbrs1 == nbrs2) 

print(nbrs1 is nbrs2)

# accessing 
# you cannot do indexing and slicing it is unordered 
names = {1, 2, 3} 

# print(names[0]) 


# Editing --> you cannot edit existing element in set 

# Add 

numerals = {1, 2, 3, 4} 

numerals.add(5) # --> hashing controls the index position

print(numerals) 


# update --> adds multiple items at a time 

numerals.update([6, 7, 8]) 

print(numerals) 

# Delete 

# del numerals 

# print(numerals) 

# discard --> Does not throw an error if the item not found

numerals.discard(5) 

print(numerals) 

# remove 

numerals.remove(1) 

print(numerals)

# pop 

numerals.pop() 

print(numerals) 

# clear 

numerals.clear() 

print(numerals) 

family = {'Asad', 'Sanobar', 'Tarannum', 'Huzaifa'} 

family.pop() 

family.discard('Asa')
family.remove('Asad')   

print(family) 

# operations 

n1 = {1, 2, 3, 4, 5} 

n2  = {4, 5, 6, 7, 8} 

# union 

print(n1 | n2) 

# intersection 

print(n1 & n2) 

# difference (-)

print(n1 - n2) 

print(n2 - n1) 

# symmetric diff (^) --> every element except common elements 

print(n1 ^ n2) 


# Membership 

print(1 in n1) 

print(88 in n2) 

print(88 not in n2) 

# Iteration 

for i in n1:
    print(i) 

print("****************************")
# functions 

names = {'Asad', 'Rayyan', 'Fahim'} 


print(len(names))
print(min(n2)) 
print(max(n1)) 
print(sum(n1)) 
print(sorted(n1)) 

# union function  --> same as union operation 

print(n1.union(n2)) 

# n1.update(n2) 

print("union updated method result: ", n1) 

print(n2) 

# intersection  function 

print(n1.intersection(n2)) 

# n1.intersection_update(n2) 

print("instersection updated method result: ", n1) 

# difference function 

print(n1.difference(n2)) 

# n1.difference_update(n2) 

print("difference update method result: ", n1)

# symmetric diff function 

print(n1.symmetric_difference(n2))  

n1.symmetric_difference_update(n2)

print("symmetric diff update method result: ", n1) 


# isdisjoint 
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6} 

print(s1.isdisjoint(s2)) 

# issubset
s3 = {3, 4} 

print(s3.issubset(s2))

# issuperset

print(s2.issuperset(s3)) 

# copy --> creates shallow copy 

locations = {'Pune', 'Ahmednagar', 'Bhusaval'} 

cities = locations.copy()

print(locations)
print(cities) 

# Frozenset --> immutable version of python set object 

# creation 

fs = frozenset({1, 2, 3}) 

print(fs)

print(type(fs)) 

# 2D 

numbers = {1, 2, 3, frozenset([4, 5, 6])} 
fs1 = frozenset({1, 2, 3, frozenset({4, 5, 6})}) 


print(numbers)
print(fs1) 

# Set comprehension 

evens = {even for even in range(1, 11) if even%2 == 0 }

print(evens)




























