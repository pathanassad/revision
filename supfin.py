# write a program to convert integer to string

number = int(input('Enter a number:')) 

digits = '0123456789'
result = ''  

while number != 0:
    result =  digits[number % 10] + result 
    number = number // 10 


print(result) 
print(type(result)) 




