#Q3.Create a class Rectangle with length and width.
# Add a method to calculate and return the area

class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
    
r1 = Rectangle(10,5)
print("Length of Rectangle: ",r1.length)
print("Width of Rectangle: ",r1.width)
print("Area Of Rectangle: ",r1.area())      