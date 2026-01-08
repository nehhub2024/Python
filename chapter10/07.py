# constructor


class Employee:
    language ="java"
    salary=100000
    age=20
    
    def __init__(self,name,salary,language):
        self.name = name
        self.salary= salary
        self.language = language 
        print("I am creating an object")
     #  dunder method
     
    def love(self):
     print(f"The name of the person is {self.name} and salary of the person is {self.salary}") 
     
    @staticmethod 
    def wish():
        print("Good Morning") 
        
harry = Employee("Harry",100000,"Java")
harry.name = "Harry"

print(harry.name,harry.language,harry.salary,harry.age)
