#Q16.
#Given a list of strings, use filter() to keep only strings with length greater than 4.
strings = ["apple", "banana", "kiwi", "grape", "orange"]
long_strings = list(filter(lambda x: len(x) > 4, strings))
print(long_strings)