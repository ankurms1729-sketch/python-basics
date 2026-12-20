f=open("myfile.txt","r")
while True:
    line=f.readline() 
    print(line)

    if not line:
        break


f=open("myfile.txt","w")
lines=["hello world\n","welcome to python 100 days target\n","have a nice day\n"]
f.writelines(lines)
f.close()
