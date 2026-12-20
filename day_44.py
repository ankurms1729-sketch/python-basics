import math
reslult = math.sqrt(25)
print(reslult) 

#short code for above code

from math import sqrt,pi
reslult = sqrt(25)*pi
print(reslult)

#short code for above code
from math import *
reslult = sqrt(25)*pi
print(reslult)

#as we have imported all the function of math module we can directly use them without math. prefix
import math as m
reslult = m.sqrt(25)*m.pi
print(reslult)

#dir function is used to find all the function of a module

import math
print(dir(math))

#help function is used to find the use of a function in a module
from welcome import *
welcome()
print(name)