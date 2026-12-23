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







