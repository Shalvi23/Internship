#Q9.Use map()to calculate the cube of each number in a list.

numbers = [1,2,3,4,5]
result = list(map(lambda x: x**3,numbers))
print(result)