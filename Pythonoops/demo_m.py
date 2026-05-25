
'''class A:
    def __init__(self,a):
        self.a=a
    def __getattribute__(self,name):
        print(f"getting the attribute {name}")
        return super().__getattribute__(name)
    def __getattr__(self,name):
        return " error couldnt find"

obj=A(11)
print(obj.a)'''
class A:
    def __init__(self,a):
        self.a=a
    def __getattribute__(self,name):
        print(f"getting the attribute {name}")
        return super().__getattribute__(name)
    def __getattr__(self,name):
        return f"attribute {name} not found"
    def __str__(self):
        return f"obj of a as {self.a}"
    def __repr__(self):
        return f"obj of a with {self.a}"

obj=A(11)
print(obj)
it=iter range(1,5)
print(next(it))