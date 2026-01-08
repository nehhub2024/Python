class calculator:
    def __init__(self, n):
        self.n = n
        
    def square(self):
        print(f"The square is {self.n*self.n}")
        
            
    def cube(self):
        print(f"The square is {self.n*self.n*self.n}")
            
            
    def squareroot(self):
        print(f"The square is {self.n**1/2}")
     
    @staticmethod 
    def greet():
        print("Hello world")    
            
a = calculator(4)
a.greet()
a.square()           
a.squareroot()
a.cube()