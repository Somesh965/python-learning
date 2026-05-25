'''Create class Person with a constructor __init__(name). Create class
Student(Person) with constructor __init__(name, roll). Use super() to call the
parent constructor'''

class Person:
    def __init__(self,name):
        self.name=name
    #def display(self):
        print("person name: ",name)
class Student(Person):
    def __init__(self,name,roll):
        super().__init__(name)
        self.roll=roll
    #def display(self):
        #super().display()
        print("roll no: ",roll)
p=Student("somu",349)



