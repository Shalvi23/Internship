#Q17.Given a list of numbers, use filter() to keep only multiples of 5

numbers = [10,17,5,56,55,60]
result = list(filter(lambda n: n % 5 == 0,numbers))
print(result)