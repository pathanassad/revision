# Creating Strings 

s = 'Hello' 
s = "World" 

# for multiline strings 
s = '''I am doing great'''
s = """How about you???""" 

s = str('I am good')
print(s)  

# Accessing substring from a string 
# Indexing 

s = 'hello world'  

# postive indexing 
print(s[0]) 

# negative indexing 

print(s[-1]) 


# Slicing 

s = 'I am still learning' 

print(s[0:10]) 

print(s[2:]) 
print(s[:4]) 
print(s[:]) 
print(s[0:10:2])
print(s[::2])
print(s[6:0:-1])
print(s[6:0:-2])
print(s[::-1])
print(s[:]) 

print(s[-8:])
print(s[-1:-9:-1]) 

# Editing Strings 

s = 'slow and steady wins the race' 
# s[0] = 'S' 

# Python strings are immutable 

# Deleting a String 

s = 'Asad Pathan' 

del s 
# del s[-1:-7:2]

# print(s) 

# Operations on Strings 

print('Kashmir' + ' ' + 'Pune') 

print('Pune'*5)
print('Pune'+ str(5))

print('delhi' == 'pune') 
print('delhi' != 'pune') 
# we are comparing strings lexiograhically based on ascii number value 
print('delhi' > 'pune')

# logical 
print('Hello' and 'world')

print('hello' or 'world') 

print(not '')
print(not 'Asad') 

# loops
for i in 'Asad':
    print(i) 

for i in 'Pune':
    print('Asad')

# membership 
print('P' in 'Pune')
print('P' not in 'Pune')

# common functions 
print(len('Hello  world')) 

print(max('hello world')) 

print(min('hello world'))

print(sorted('hello world'))
print(sorted('hello world', reverse=True)) 


# string functions 

s = 'sanobar sayyed' 

print(s.capitalize()) 

print(s.title()) 

print(s.upper())

print(s.lower())

print(s.swapcase()) 

 
print(s.count('s')) 

print(s.find('sayyed')) 

print(s.index('sanobar')) 

print(s.startswith('sa'))

print(s.endswith('ed')) 


name = 'Asad' 

gender = 'male'

age = '25'

location = 'Pune'


print('My name is {} and my gender is {}'.format(name, gender))

print('My name is {1} and my gender is {0}'.format(gender, name)) 

print(s.isalnum())

print(name.isalpha()) 
print(age.isdigit()) 

print(location.isidentifier())


sentence = 'I am still revising and actively applying' 

print(sentence.split()) # default space 

print(' '.join(['I', 'am', 'still', 'revising', 'and', 'actively', 'applying'])) 



print(sentence.replace('applying', 'apply'))



print('Hello        '.strip()) 

















