class Employee:
    company = "ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")
     
# class Programmer:
#     def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")
        
#     def showLanguage(self):
#         print(f"The name is {self.name} and he is good with {self.language} language")            
        
class Programmer(Employee):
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
print(a.company, b.company)        