
#Shape Calculator
#Create an abstract class Shape with an abstract method area(). Create subclasses Rectangle and Circle. Calculate and display the area of each shape.
from abc import ABC, abstractmethod

class Shape(ABC):
    def area(self):
        pass

class rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth
    
class circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius
    
rect = rectangle(5, 10)
print("Area of rectangle:", rect.area())

circ = circle(7)
print("Area of circle:", circ.area())