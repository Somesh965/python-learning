class A:
    def __init__(self,a):
        self.__a=a
    @property
    def m1(self):
        return self.__a
    @m1.setter
    def m1(self,b):   #new variable
        self.__a=b

obj=A(10)
print(obj.m1)
obj.m1=20
print(obj.m1)