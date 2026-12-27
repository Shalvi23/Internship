#Q6.Given a list of strings,
# use map() to convert all strings to uppercase.

strings = list(map(str, input("Enter Strings: ").split()))
result = list(map(lambda x: x.upper(),strings))

print(result)