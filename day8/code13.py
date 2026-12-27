#Q13.
#Given a list of numbers, use filter() to extract numbers greater than 50.
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
greater_than_50 = list(filter(lambda x: x > 50, numbers))
print(greater_than_50)