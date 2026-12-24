#Q13. Use filter() to extract numbers greater than 50 from a list.
numbers = [22,87,33,45,89,57]
result = list(filter(lambda x: x >= 50, numbers))
print(result)
