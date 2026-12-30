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

# types of arguments
# Default Argument 

def power(a=1, b=1):
    return a**b

print(power()) 

# positional argument --> default behaviour 

# keyword argument 




