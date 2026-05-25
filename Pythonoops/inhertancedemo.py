class A:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def m1(self,z):
        print(self.x)
class B(A):
    def __init__(self,x,y,z):
        super().__init__(self,x,y)
        self.z=z
    def m1(self):
        super().m1()
