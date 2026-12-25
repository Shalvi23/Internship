#Q14.Create a class Battery with capacity.
#Create a class Mobilethat contains a Batteryobject.
#Display mobile and battery details.

class Battery:
    def __init__(self,capacity):
        self.capacity = capacity

class Mobile: 
    def __init__(self,name,battery):
        self.name = name
        self.battery = battery

    def display(self):
        print("Mobile: ",self.name)
        print("Battery: ",self.battery.capacity)

b = Battery(5000)
m = Mobile("vivo", b)
m.display()