#6.Create a set of even numbers from 1 to 20 using a loop.

even = set()
for i in range(1,21):
    if i % 2 == 0:
        even.add(i)

print(even)