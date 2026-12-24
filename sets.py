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

















