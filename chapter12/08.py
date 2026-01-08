try:
    a=int(input("Enter the number"))
    print(a)
except Exception as e:
    print(e)
    
finally:
    print("I am inside the finally")      
    # chalta h