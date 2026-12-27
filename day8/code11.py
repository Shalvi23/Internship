#Q11.
#Given a list of integers, use filter() to extract all even numbers.
integers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, integers))
print(even_numbers)
