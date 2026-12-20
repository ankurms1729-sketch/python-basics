Marks=[12,56,35,66,77,45]

index=0
for mark in Marks:
    index+=1
    print(mark)
    if(index==3):
        print("Ankur MAurya:66")




    #shortcut for above code
    
    for index,mark in enumerate(Marks):
        print(mark)
        if(index==3):
            print("Ankur MAurya:66")
