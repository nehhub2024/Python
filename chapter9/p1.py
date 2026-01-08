f=open("p1F.txt")
c=f.read()
if("star" in c):
    print("The word star is present in the c")
else:
    print("The word star is not present in the c")    
f.close()