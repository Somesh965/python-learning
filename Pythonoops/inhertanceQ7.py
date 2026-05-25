'''Create class MathOps with a static method add(a, b). Create class
AdvancedOps(MathOps) and use the static method without overriding it'''


class Mathops:
    @staticmethod
    def add(a,b):
        sum=a+b
        return sum
class Advance(Mathops):
    pass

a=Advance.add(3,4)

print(a)




