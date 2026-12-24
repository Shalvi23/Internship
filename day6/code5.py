#Q5.Use map() to find the length of each string in a list of names

names = ["Shalvi", "Shraddha", "Radha", "Anny", "Shahin"]
result = list(map(lambda s: len(s),names))
print(result)
