'''Q2Write a function operate(device) that calls device.start().
Pass in objects of Car, Computer, and WashingMachine — all of which define a start()
method, but share no inheritance relationship.
Show that Python’s polymorphism works through behavior, not type.'''

def operate(device):
    device.start()

class Car:
    def start(self):
        print("car start")
class Computr:
    def start(self):
        print("computer")

class Washing:
    def start(self):
        print("washing start")

c=Car()
c1=Computr()
w=Washing()
l=[c,c1,w]
for i in l:
    i.start()
'''operate(c)
operate(c1)
operate(w)'''
