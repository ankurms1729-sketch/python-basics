a=input("Enter your number:")

print(f"Multiplication table of {a} is:")

try:
    a = int(a) # This will raise a ValueError if the input cannot be converted to an integer.
    for i in range(1, 11):
        print(f"{a} x {i} = {int(a) * i}")
except ValueError:
    print("Please enter a valid integer.")

except IndexError:
    print("An IndexError occurred. Please check your code for any out-of-range index access.")



print("This is the end of the program.")