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











 