try:
    l=[1,2,3,4,5]
    i=int(input("Enter the index of the list:")) # This will raise a ValueError if the input cannot be converted to an integer.
    print(l[i]) # This will raise an IndexError if the index i is out of range for the list l.
except:
    print("Please enter a valid integer.")

finally:
    print("This is the end of the program.")