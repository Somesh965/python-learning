class Person:
    def __init__(self,name):
        self.name=name
    def learning(self):
        print(f"my name is:{self.name}")
class Student(Person):
    def __init__(self,name,roll):
        super().__init__(name)
        self.roll=roll
    def learning(self):
        super().learning()
        print(f"roll no:{self.roll}")
class Cvcorp(Student):
    def learning(self):
        super().learning()
        print("i am learing python")

c=Cvcorp("somesh",522)
c.learning()




