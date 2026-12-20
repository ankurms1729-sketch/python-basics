x=4
print(x)

def hello():
    global x
    x=5
    print(f"hello:{x}")
    print("Hello welcome to python 100 days target")

hello()
print(f"outside function:{x}")