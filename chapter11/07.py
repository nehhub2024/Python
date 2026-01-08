class Number:
    def __init__(self,n):
        self.n = n
        
    def __add__(self,num):
        return self.n + num.n
    
n = Number(1)
m = Number(2)
print(n+m)       


class Number1:
    def __init__(self,n):
        self.n = n
        
    def __mul__(self,num):
        return self.n * num.n
    
n = Number1(1)
m = Number1(2)
print(n * m)     


# sub (-), truediv(/), floordiv(//)