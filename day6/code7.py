#Q7.Use map() to convert a list of strings to uppercase.

name = ["Shalvi", "Shraddha", "Shahin", "Anny"]
result = list(map(lambda x: x.upper(),name))
print(result)