with open ("myfile.txt", "r") as f:
    f.seek(10)

    print(f.tell())

    data=f.read(5)
    print(data)