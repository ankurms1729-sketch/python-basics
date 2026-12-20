def average(a=6,b=8):
    avg = (a + b) / 2
    print(f"The average is {avg}")

average(3, 5)
average(10, )

def name(first_name, middle_name="Kumar", last_name="Maurya"):
    print(f"Hello {first_name} {middle_name} {last_name}")

name("Rohit","Singh")


def average(*numbers):
    sum = 0
    for i in numbers:
        sum += i
    avg = sum / len(numbers)
    print(f"The average is {avg}")

average(3, 5)
average(10, 20, 30, 40)



def name(**name):
    print(type(name))
    print(f"Hello {name['first_name']} {name['middle_name']} {name['last_name']}")

name(first_name="Rohit", middle_name="Kumar", last_name="Singh")


def average(*numbers):
    sum = 0
    for i in numbers:
        sum += i
    return sum / len(numbers)


c=average(3, 5)
d=average(10, 20, 30, 40)
print(c)
print(d)

