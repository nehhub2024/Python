
marks=int(input("Enter the marks of student"))

if(marks<=100 and marks>=90):
    print("Outstanding")
elif(marks<=90 and marks>=80):
    print("Excellent")
elif(marks<=80 and marks>=70):
    print("A")
elif(marks<=70 and marks>=60):
    print("B")
elif(marks<=60 and marks>=50):
    print("C")
elif(marks<=50 and marks>=40):
    print("D")

else:
    print("Failed")
                         
print("Better luck next time")                         