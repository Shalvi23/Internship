#Q20.Create a class Product with name and price.Create a class Order 
#that contains multiple products.
#Add a method to calculate the total order amount.

class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price

class Order:
    def __init__(self,products):
        self.products = products

    def total(self):
        sum = 0
        for p in self.products:
            sum += p.price
        return sum

p1 = Product("Laptop",50000)
p2 = Product("Mouse", 500)
p3 = Product("Keyboard", 1000)

o = Order([p1,p2,p3])
print("Total Amount: ",o.total())

