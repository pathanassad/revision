email = input('Enter your email ')
password = input('Enter your password') 


if email == 'pathanassad@gmail.com' and password == 'iamasad':
    print('Login success') 

elif email == 'pathanassad@gmail.com' and password != 'iamasad':
    print("Incorrect password") 

elif email != 'pathanassad@gmail.com' and password == 'iamasad':
    print("Incorrect email") 


else:
    print("Invalid email or password")




