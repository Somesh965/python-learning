'''Create a Vector class that supports:
• + operator → add coordinates
• == operator → compare equality
Show how operator overloading gives natural polymorphism to user-defined classes.'''

class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self, other):
        return Vector(self.x+other.x, self.y+other.y)
    def __eq__(self, other):
        if self.x==other.x and self.y==other.y:
            return "True"
        return "False"
v1=Vector(2,4)
v2=Vector(4,4)
v3=v1+v2
print(v3.x,v3.y)
print(v1==v2)