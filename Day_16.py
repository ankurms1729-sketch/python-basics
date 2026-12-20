# import os

# print("Hello World from.......")
# os.system("Python --version")

x=int(input("Enter a number:"))

match x:
    case 0:
        print("Zero")

    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case 4:
        print("Four")

    case _:
        print("Greater than 4") 
