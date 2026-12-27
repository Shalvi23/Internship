#Q18.
#From a list of integers, use filter() to select even numbers, then use map() to square them.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
squared_evens = list(map(lambda x: x ** 2, even_numbers))
print(squared_evens)
