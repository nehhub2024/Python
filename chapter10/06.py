

class Employee:
    language ="java"
    salary=100000
    age=20
    
    def love(self):
     print(f"The name of the person is {self.name} and salary of the person is {self.salary}") 
     
    @staticmethod 
    def wish():
        print("Good Morning") 
        
harry = Employee()
harry.name = "Harry"
    
harry.love()
harry.wish()
 