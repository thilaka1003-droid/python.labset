# Base class
class Shape:

    def area(self):
        return 0


# Derived class for Triangle
class Triangle(Shape):

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Derived class for Circle
class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


# Derived class for Rectangle
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


# Main function
def main():

    print("Triangle")
    triangle = Triangle(10, 5)
    print("Area of Triangle:", triangle.area())

    print("---------------------------------")

    print("Circle")
    circle = Circle(7)
    print("Area of Circle:", circle.area())
    print("---------------------------------")

    print("Rectangle")
    rectangle = Rectangle(8, 4)
    print("Area of Rectangle:", rectangle.area())


# Calling main function
main()