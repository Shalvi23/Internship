#Q17.
#Given a list of strings, use filter() to remove empty strings.
strings = ["apple", "", "banana", "", "kiwi", "", "grape", "", "orange"]
non_empty_strings = list(filter(lambda x: x != "", strings))
print(non_empty_strings)