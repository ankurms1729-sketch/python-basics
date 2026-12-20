mess = str(input("Enter your Message: "))

if len(mess) > 3:
    a = mess[1:] + mess[0]
    print(a)

else:
    a=mess[1] + mess[0]
    print(a)