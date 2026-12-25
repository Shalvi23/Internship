#Q8.Create a class Temperature with a Celsius value.
# Add a method to convert it to Fahrenheit.

class Temperature:
    def __init__(self,celsius):
        self.celsius = celsius

    def convert(self):
        return (self.celsius * 9/5) + 32

t = Temperature(30)
print("Fahrenheit: ", t.convert())