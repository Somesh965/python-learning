'''Create class A with method show(). Create class B(A) that overrides show() and
also calls the parent method using super().'''

class A:
    def show(self):
        print("A is captal letter")
class B(A):
    def show(self):
        super().show()
        print("B is captal letter")
b=B()
b.show()