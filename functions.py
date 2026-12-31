# create a function 
# two principles 
# --> abstraction & Decomposition 


# def is_even(i):
#    """this is a doc string"""
# body (logic) 
# return statement  --> optional 

def is_even(num):
    """
    This function tells you whether the number is even or odd
    input - any valid integer
    output - True/False
    Created on - 30th Dec 2026
    """
    if type(num) == int:
        if (num%2 == 0):
            return True
        return False 
    else:
        return "Invalid Data type" 
    
print(is_even(2)) 
print(is_even.__doc__) 

# types of arguments
# Default Argument 

def power(a=1, b=1):
    return a**b

print(power()) 

# positional argument --> default behaviour 

# keyword argument --> when unaware of parameters positions

print(power(b=3, a=2)) 

# args --> it will become tuple
# allows us to pass a variable number of non-keyword argmuments to a function 


def multiply(*args):
    product = 1 

    for i in args:
        product = product * i
    print(product)
    return product 



multiply(2,2, 2 ,2) 


# **kwargs --> it will become dict
#  allows us to pass any number of keyword arguments. 
# keyword arguments mean that they contain a key-value pair, like a python dict. 

def display(**kwargs):
    for key,value in kwargs.items():
        print(key, ": ", value) 


display(india='delhi', iran='tehran', italy='rome') 

# order of argmuments matter (normal -> *args -> **kwargs)

def test(a, b, *args, **kwargs):
    result = a + b 
    test = 0
    dicts = {}
    for i in args:
        test = test + i 

    for key, value in kwargs.items():
        dicts[key] = value 


    print(result) 
    print(test) 
    print(dicts) 



test(1, 1, 2, 2, 2, name='Asad', age=25) 

# how funcs are executed in memory/ram?
# lifetime of function starts when it is called and it is destroyed after return in Frames. 

# without return statement --> if there is no return statement in function python returns None by default.


# variable scope 
# global and local vars can have same name 


def g(y):
    print(x)
    print(x+1)

x = 5 
g(x)
print(x) 

def h(y):
    global x  # not a good practice 
    x += 1

x = 5
h(x)
print(x) 


# nested functions 

def f():
    def g():
        print('inside function g') 
    g()
    print('inside function f') 


f() 

# we cannot access/call the inner function from the main program, it is hidden to it

def maths():
    def add(*args):
        sum = 0 
        for i in args:
            sum = sum + i
        return sum 
    test = add(1, 2, 2)
    return test 

result = maths() 

print(result) 



# inside function g
# 