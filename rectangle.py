class Rectangle:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def printArea(self):
        area = (self.a * self.b)
        print("{} is edge length of a, {} is edge length of b, "
              "and area of this rectangle is {}".format(self.a, self.b, area))

    def printPerimeter(self):
        perimeter = (self.a + self.b) * 2
        print("{} is edge length of A, {} is edge length of B, "
              "and area of this rectangle is {}".format(self.a, self.b, perimeter))


rct1 = Rectangle(10, 15)
rct1.printArea()
rct1.printPerimeter()
