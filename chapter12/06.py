a = int(input("Enter the 1st number"))
b= int(input("enter the 2nd number"))

if(b==0):
    raise ZeroDivisionError("Hey our program is not meant to be divided by 0")
else:
    print(f"The num is {a/b}")