from math import pi,pow


def greet(fx):
    def mfx(r):
        print("Good Morning")
        fx(r)
        print("Thanks for using this function")
    return mfx

@greet
def area_of_circle(r):
    area_of_circle=pi*(pow(r,2))
    print(area_of_circle)

area_of_circle(4)