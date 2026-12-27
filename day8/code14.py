#Q14.
#Given a list of numbers, use filter() to extract numbers divisible by 3.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
divisible_by_3 = list(filter(lambda x: x % 3 == 0, numbers))
print(divisible_by_3)