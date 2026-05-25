'''Create:
• Class Sorter with change(strategy) method. Separate strategy classes: BS, MS, QS,
each implementing a different logic method.
Demonstrate how polymorphism can be achieved without inheritance by using
interchangeable strategy objects.'''


class sorter:
    def change(self,stra):
        stra.logic()

class Bs:
    def logic(self):
        print("BS")
class Ms:
    def logic(self):
        print("ms")
class qs:
        print("qs")
obj=Bs()
obj=Ms()
obj=qs()

