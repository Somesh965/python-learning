class A:
    x=20
    def __init__(self,x,y):
        print("initializing A")
        self.a=x
        self.b=y
    def m1(self):
        self.x=50
        print("A")
obj=A(1,2)
print(obj.x)
A.x=30
obj.m1()
c=A(3,4)
d=A(5,6)
ob=A(7,8)
print(c.x)
print(obj.x)
