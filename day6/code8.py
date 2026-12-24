#Q8.Use map() to add 5 to every element in a list.

numbers = [1,2,3,4,5]
result = list(map(lambda x: x+5,numbers))
print(result)