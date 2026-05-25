'''Implement hierarchical inheritance using a base class Vehicle and two child
classes Car and Bike, each defining a method wheels().'''

class Vehicle:
    def wheels(self):
        print("vehicle wheels")
class car(Vehicle):
    def wheels(self):
        super().wheels()
        print("car 4 wheels")
class bike(Vehicle):
    def wheels(self):
        super().wheels()
        print("bike 2 wheels")
c=car()
b=bike()

c.wheels()
b.wheels()





