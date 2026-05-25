class A:
    def __init__(self):
        self.rollno=0
    def __iter__(self):
        return self
    def __next__(self):
        if self.rollno<10:
            self.rollno+=1
            return self.rollno
        raise StopIteration("stopped")
obj=A()
for i in obj:
    print(i)


'''it=iter(obj)
while True:
    try:
        print(next(obj))
    except StopIteration as e:
        break'''

def fun(x):
    for i in range(x):
        yield i

it=fun(5)
print(next)
print(next)
print(next)


'''a=200
def fun():
    a=100
    print(a)
fun()
print(a)'''


a=200
def fun():
    a=100
    print(a)
    def fun1():
        global a
        a=50
        print(a)
    fun1()
    print(a)
fun()
print(a)
#key words-local,enclose,global ,bulit in