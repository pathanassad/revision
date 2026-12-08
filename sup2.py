string = input('Enter a string: ') 


result = '' 

result = string[::-1] 

if(result == string):
    print('String is palindrome')
else:
    print('String is not palindrome') 



# second approach 

text = input('Enter a string: ') 

flag = True 

for i in range(0, len(text)//2):
    if text[i] != text[len(text) - i -1]:
        flag = False 
        print('Not a palindrome')
        break

if flag:
    print('Palindrome') 


    