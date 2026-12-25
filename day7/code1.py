#Q1.Create a class Person with attributes: name and age. Create an object and print its details


class Person:
    def __init__(self,name,age):
        self._name = name
        self._age = age

    def display(self):
        print("Name: ",self._name)
        print("Age: ",self._age)

p1 = Person("Shalvi",21)
p1.display()