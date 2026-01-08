m1=int(input("Enter the marks of m1 "))
m2=int(input("Enter the marks of m2 "))
m3=int(input("Enter the marks of m3 "))

total_percentage=((m1+m2+m3)*100)/300

if(total_percentage>=40 and m1>=33 and  m2>=33 and m3>=33):
    print("Passed",total_percentage)
else:
    print("failed",total_percentage)    
print("Thankyou")