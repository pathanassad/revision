# write a program to add number of words in a list without split

string = input('Enter a String: ') 


array = [] 
temp = ''

for i in string:
    if(i!= ' '):
        temp = temp + i 
    else:
        array.append(temp)
        temp = '' 


array.append(temp) 


print(array) 

# write a program to convert a string to title case without using title() function 

text  = input('Enter a string: ') 

for i in text.split():
    print(i[0].upper() + i[1:].lower(), end=' ') 
        


