#Q7.Given a list of names, use map() to return the length of each name.

names = list(map(int, input("Enter names: ")))
result = list(map(lambda x: len(names),names))

print(result)