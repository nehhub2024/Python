class Employee:
    # multi inheritance
    company = "ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")
       
class coder(Employee):
    name="MS software"      
    def showname(self):
        print(f"The name of the person is {self.name}") 
       
class Programmer(coder):
    company="ITC Infotech"
    def showlanguage(self):
        print(f"The name is {self.name} and he is good in {self.language}")
           
        
        
a = Employee()
a.name="neha"
a.salary=120000
a.show()        
        

 
b = Programmer()
b.name="yuu"
b.language="Java"
b.showlanguage()

c = coder()
c.name="HArry"
c.showname()

print(a.company, c.company,b.company)                