class Employee:
    salary = 234
    increment = 20
    @property
    def SalaryAfterIncremenet(self):
        return(self.salary + self.salary * (self.increment/100))
    
    @SalaryAfterIncremenet.setter
    def SalaryAfterIncremenet(self,salary):
        self.increment=((salary/self.salary)-1)*100 
    
e = Employee()
# print(e.SalaryAfterIncremenet)    
e.SalaryAfterIncremenet = 280
print(e.increment)