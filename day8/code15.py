#Q15.
#Given a list of numbers, use filter() to extract negative numbers.
numbers = [1, -2, 3, -4, 5, -6, 7, -8, 9, -10]
negative_numbers = list(filter(lambda x: x < 0, numbers))
print(negative_numbers)