
def second(lst):

    lst_to_set = set(lst) 
    if len(lst_to_set) < 2:
        return None 

    lst_to_set.remove(max(lst_to_set)) 

    return max(lst_to_set) 


second_largest = second([12, 44, 8, 6, 77, 69]) 


print('second largest element is: ', second_largest) 


# second approch 


def second_largest(lst):

    largest  = second = float('-inf') 

    if (len(lst) < 2):
            return None 
    
    for num in lst: 
         if (num > largest):
              second = largest 
              largest = num 

         elif (num  >  second and num != largest):
            second = num 


    if (second == float('-inf')):
         return None 

    return second 


second_largest = second_largest([12, 44, 8, 6, 77, 69])
             
print('second largest via single pass: ', second_largest) 




        

    