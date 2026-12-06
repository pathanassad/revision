current_population = 10000 

for i in range(10, 0, -1): 
    print(i, current_population) 
    current_population = current_population/1.1 



#  sequence 
n = int(input('Enter any number ')) 

result = 0 
fact = 1 

for i in range(1, n+1):
    fact = fact * i
    result = result + i/fact 

print(round(result, 2))

# nested loops 

for i in range(1, 5):
    for j in range(1, 5): 
        print(i, j) 



# pattern 

for i in range(1, 4):
    for j in range(1, i+1):
        print('* ', end='') 
    print() 



# pattern 
n = int(input('Enter no of rows'))

for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end='')
    for k in range(i-1, 0, -1):
        print(k, end='') 

    print() 




# loop control 
# break 

for i in range(1, 6):
    if (i == 3):
        break 
    print(i)

# continue 

for i in range(1, 6): 
    if (i==3):
        print("skipping ", i)
        continue 
    print(i) 

















    
