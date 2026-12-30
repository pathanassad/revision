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


# operations 

# membership 

print('name' in student) 

# Iteration 

know = {'name': 'Rumana', 'gender':'Female', 'age': 22} 


for i in know:
    print(i, ": ", know[i]) 


# Functions 

print(len(know)) 


print(sorted(know)) 

print(min(know)) 

print(max(know)) 


print(know.items()) 

print(know.keys()) 

print(know.values()) 


n1 = {1: 2, 3: 4, 4: 5}

n2 = {4: 7, 6:8} 


n1.update(n2) 

print(n1)

# Comprehension 


# { key:value for vars in iterable }

squares = {i:i*i for i in range(1, 11)}
print(squares) 

distances = {'delhi':1000, 'pune':1000, 'mumbai':3000} 

distance_in_miles = {i:j*0.6213 for i, j in distances.items()} 

print(distance_in_miles) 

days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"] 

temp = [30.5, 32.6, 31.8, 33.4, 29.8, 30.2, 29.9] 



weather = {key:value for key, value in zip(days, temp)} 

print(weather) 

# if condition

products = {'phone':10, 'laptop':0, 'charger':32, 'tablet':0} 

products_result = {key:value for key, value in products.items() if value != 0} 

print(products_result) 

# nested comprehension 

table = {i:{j:i*j for j in range(1, 11)} for i in range(2, 5)}

print(table) 


