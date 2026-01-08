a=90
# Global variable

def fun():
    a=3
    # local variable
    print(a)
    

print(a)
fun()    


a=90
# Global variable

def fun():
    global  a
    a=3
    # local variable
    print(a)
    
fun()   
print(a)
 