#Q17.Create a class Itemwith name and price. 
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class item:
    def __init__(self,name,price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self,items):
        self.items = items

    def total(self):
        sum = 0
        for i in self.items:
            sum += i.price
        return sum

i1 = item("Pen",10)
i2 = item("Book",50)
i3 = item("Bag",500)

c = Cart([i1,i2,i3])
print("Total Price: ",c.total())


