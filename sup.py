# Find the length of the string  without using len() function  

s = input('Enter a string: ') 


length = 0 

for i in s: 
    length +=1 


print('The length of the string is: ', length)
 

# Extract username from a given email 

email = input('Enter your email: ') 

# approach 1
for i in email:
    if(i == '@'):
        break
    else:
        print(i, end='') 

print() 




# approach 2
# username = '' 

# for i in email:
#     if(i=='@'):
#         break
#     username += i 


# print('The username is: ', username)


# count the frequency of a character in a string 

text = input('Enter a string: ') 

char = input('Enter a character to count its frequency: ') 


frequency = 0 

for i in text:
    if(i==char):
        frequency += 1 


print('The frequency of the character', char, 'is: ', frequency) 

