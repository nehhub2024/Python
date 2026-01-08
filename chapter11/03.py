class teacher:
    a=1
class Student(teacher):
    b=2
class Kid(Student):
    c=3
    
        
o = teacher()
print(o.a)
# print(o.b)

o = Student()
print(o.a,o.b)

o = Kid()
print(o.a,o.b,o.c)       

# multilevel of inheritance