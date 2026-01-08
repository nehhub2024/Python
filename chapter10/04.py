# self info
class Employee:
    language = "Python"
    salary = 1200000

    def getInfo(self):
     print(f"The language is {self.language}. The salary is {self.salary}")
    
harry = Employee() 
harry.language = "Javascript"
# This is an instance attribute 

# or
harry.getInfo()

# or
# Employee.getInfo(harry)  
