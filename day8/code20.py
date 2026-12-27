#Q20.
#From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert them
#to lowercase.
strings = ["Python", "is", "a", "great", "PROGRAMMING", "language"]
filtered_strings = list(filter(lambda x: len(x) > 3, strings))
lowercase_strings = list(map(lambda x: x.lower(), filtered_strings))
print(lowercase_strings)
