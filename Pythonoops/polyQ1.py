'''Create a class Animal with make_sound() and derived classes Dog, Cat, Cow that
override it.
Demonstrate polymorphism by iterating over a list of different animal objects and calling
make_sound().'''

class Animal:
     def make_sound(self):
        print("Barking")
class Dog(Animal):
     def make_sound(self):
         print("DOG")

class Cat(Animal):
     def make_sound(self):
         print("CAT")

class Cow(Animal):
    def make_sound(self):
        print("COW")
obj = Dog()
obj1 = Cat()
obj2 = Cow()
li = [obj,obj1,obj2]

for i in li:
     i.make_sound()
