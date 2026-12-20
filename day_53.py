# map() function is used to apply a function to all the items in an iterable (like list, tuple etc.) and returns a map object (which is an iterator). The syntax of map() function is:
def cube(x):
    return x*x*x
print(cube(3))

l=[1,2,3,4,5]

newl=list(map(cube,l))
print(newl)

#filter() function is used to filter the items in an iterable (like list, tuple etc.) based on a function that tests each item and returns True or False. The syntax of filter() function is:
def is_even(x):
    return x%2==0
l=[1,2,3,4,5]
newl=list(filter(is_even,l))
print(newl)

#reduce() function is used to apply a function of two arguments cumulatively to the items of an iterable (from left to right) to reduce the iterable to a single value. The syntax of reduce() function is: 
from functools import reduce
def add(x,y):
    return x+y
l=[1,2,3,4,5]
result=reduce(add,l)
print(result)