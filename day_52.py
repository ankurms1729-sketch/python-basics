# A lambda function is a small anonymous function that can take any number of arguments, but can only have one expression.   
def double(x):
    return x*2

double=lambda x: x*2

print(double(5))

print(double(10))

avg=lambda a,b: (a+b)/2

print(avg(10,20))