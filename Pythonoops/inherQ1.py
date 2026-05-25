'''Create a base class Animal with a method sound(). Create a derived class Dog
that overrides the sound() method. Demonstrate method overriding.'''
class Animal:
    def sound(self,barking,name):
        self.barking=barking
        self.name=name
        print("dog barking")
class dog(Animal):
   def sound(self,barking,name):
       super().sound(barking,name)
       print("tom barking")
d=dog()
d.sound("bark","tom")