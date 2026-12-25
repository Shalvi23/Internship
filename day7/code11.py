#Q11.Create a class Engine with attribute power.
#Create a class Car that has an Engine object.
#Display car and engine details.

class Engine:
    def __init__(self,power):
        self.power = power

class Car:
    def __init__(self,brand,engine):
        self.brand = brand
        self.engine = engine

    def display(self):
        print("Car: ",self.brand)
        print("Engine Power: ",self.engine.power)

e = Engine(120)
c = Car("Tata",e)
c.display()