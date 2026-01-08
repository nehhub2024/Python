# super key
class Employee:
    def __init__(self):
        print("Constructor of Employee")
        
    a=1

class Programmer(Employee):
    def __init__(self):
        print("Constructor of Programmer")
        
    b=1
        
class Manager(Employee):
    def __init__(self):
        super().__init__()
        print("Constructor of Programmer")
        
    c=1
        
o = Employee()
print(o.a)

o = Programmer()
print(o.b)

o = Manager()
print(o.c)        
