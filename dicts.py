# mutable 
# empty dict 

empty = {} 

print(type(empty)) 

print(empty) 

# 1D Dictionary --> below is homo becuase every key is string

info = {'name': 'Asad', 'age':25, 'gender':'Male'} 

print(info)  

# with mixed keys 

test = {(1, 2, 3):1, 'Hello': 'world'} 

print(test) 


# 2D 

student = {
    'name': 'Akbar', 
    'college':'sppu', 
    'sem':4,
    'subjects': {
        'DSA': 50, 
        'maths': 75, 
        'Chemistry': 90 
    }
}

print(student) 

# using type conversion

d1 = dict([(1, 1), (2, 2)]) 

print(d1) 

# you cannot have duplicate keys --> it will give you the last one

d2 = {'name':'Asad', 'name':'Roman'} 

print(d2) 

# mutable items as keys are not allowed 

# d3 = {[1, 2, 3]: 'Asad'} 

# print(d3)

# Accessing items 

# [] 

print(d2['name']) 

# get 

print(d1.get(1))  


# for 2D dict

print(student['subjects']['DSA'])

# Add new key-value pair 

student['gender'] = 'Male' 

student['city'] = 'Pune' 

student['subjects']['Data Science'] = 100 



print(student) 

# Remove key-value pair 

# pop 

student.pop('sem') 
student['subjects'].pop('DSA') 
print(student) 


# popitem 

student.popitem() 

print(student) 


# del 

# del student --> entire dict will be deleted

del student['college'] 

print(student) 

# clear 


student.clear() 

print(student) 


# Editing  key-value pair

student['name'] = 'Asad' 

# student['subjects']['maths'] = 100
print(student) 








