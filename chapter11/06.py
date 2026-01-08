class Teacher:
    a = 50
    @classmethod
    def show(cls):
       print(f"The value of a is {cls.a} ")
    
    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    
    @name.setter
    def name (self,value):
        self.fname=value.split(" ")[0]   
        self.lname=value.split(" ")[1]    
     
     
t=Teacher()
t.a=90

t.name="Harry Khan"
print(t.fname, t.lname)
t.show()

      