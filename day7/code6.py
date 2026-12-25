#Q6.Create a class Calculator with methods:
#add(a, b) subtract(a, b) multiply(a, b) divide(a, b)

class Calculator:

    def add(self,a,b):
        print("Addition: ",a+b)

    def substract(self,a,b):
        print("Substraction: ", a-b)

    def multiply(self,a,b):
        print("Multiply: ", a*b)

    def division(self,a,b):
        print("divide: ",a/b)

c1 = Calculator()
c1.add(10,20)
c1.substract(10,20)
c1.multiply(10,20)
c1.division(10,20)
        