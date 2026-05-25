'''Create a function draw(shape) that works for objects of classes Circle, Square, and
Rectangle,
each implementing a draw() method.
Add another unrelated class Car with draw() and pass it — what happens and why?'''

def draw(shape):
    shape.draw()
class Circle:
    def draw(self):
        print("draw a circle")
class Rectangle:
    def draw(self):
        print("draw a rectangle")
class Square:
    def draw(self):
        print("draw a Square")
class Car:
    def draw(self):
        pass
c=Circle()
r=Rectangle()
s=Square()
c1=Car()
l=[c,r,s,c1]
for i in l:
    i.draw()
'''draw(c)
draw(r)
draw(s)'''




