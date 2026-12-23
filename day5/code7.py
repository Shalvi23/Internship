#7.Create a set containing the squares of numbers from 1 to 10.

square = set()
for i in range(1,11):
    square.add(i * i)

print(square)