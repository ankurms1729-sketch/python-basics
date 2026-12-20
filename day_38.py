a=  (input("Enter any value between 5 and 9:"))

if (a<5 or a>9 or "quick"):
    raise ValueError("Please enter a value between 5 and 9")
elif (a=="quick"):
    raise ValueError("The value cannot be 'quick'")