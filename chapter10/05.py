class Employee:
    name="Harry"
    Salary=2000000
    age=20
    
    def getInfo(self):
        print(f"The name of the person is {self.name} and the age of the person is {self.age}")
    def greet(self):
        print("Good Morning")
        
    
Neha=Employee()
# print(Neha.name,Neha.Salary,Neha.age)    
Neha.greet()
Neha.getInfo()

