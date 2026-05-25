'''Create two classes Father and Mother, both defining a method skills(). Create
class Child(Father, Mother) and check which skills() runs using MRO.'''

class Father:
    def skills(self):
        super().skills()
        print("father: Farmer")
class Mother:
    def skills(self):
        print("mother: cooking ")
class Child(Father,Mother):
    def skills(self):
        super().skills()
        print("Child: student")

c=Child()
print(Child.mro())
c.skills()