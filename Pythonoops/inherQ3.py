'''Create multi-level inheritance with classes A → B → C, each having a method
display() printing the class name. Create object of C and call display(),
showing method resolution.'''
from Tools.scripts.dutree import display


class A:
    def display(self):
        print("A is class")
class B(A):
    def display(self):
        super().display()
        print("B is class")
class C(B):
    def display(self):
        super().display()
        print("C is class")
c=C()
c.display()
C.mro()
print(C.mro())