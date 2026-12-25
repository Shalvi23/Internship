#Q4.Create a class Circle with radius.
#Add a method to calculate the area

class Circle:
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        result = 3.14 * self.radius * self. radius
        print(result)

c1 = Circle(5)
c1.area()