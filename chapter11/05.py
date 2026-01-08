class Employee:
    a = 1
    def show(self):
     print(f"The class attribute of a is {self.a}")
     
e = Employee()
e.a = 45
e.show()     

# class method
class Student:
    a = 9
    
    @classmethod
    def show(cls):
        print(f"The value of a is {cls.a}")
        
s = Student()
s.a=90
s.show()        