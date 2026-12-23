#5. Create a set of fruits. Add three new fruits and remove two 
#existing fruits.

set_fruits = {"Apple","Mango","Banana","coconut"}

set_fruits.add("kiwi")
set_fruits.add("Orange")
set_fruits.add("chiku")
set_fruits.remove("Banana")
set_fruits.remove("Apple")

print("\nUpdate fruits Set: ")
for fruit in set_fruits:
    print(fruit)