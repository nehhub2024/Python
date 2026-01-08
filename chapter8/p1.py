def greatestnumber():
    a=int(input("Enter the number: "))
    b=int(input("Enter the number: "))
    c=int(input("Enter the number: ")) 
    
    if(a>b and a>c):
        print("The greatest  number is a: ", a)  
    elif(b>a and b>c):
         print("The greatest  number is b: ", b)  
    else:
        print("The greatest number is c: ", c)
  
greatestnumber()



# or

def greatestNumber(a,b,c):
        if(a>b and a>c):
            print("a is greatest",a)    
        if(b>a and b>c):
            print("b is greatest",b)    
        if(c>b and c>a):
            print("c is greatest",c)    
            
greatestNumber(4,7,10)          
    