#Q14.Given a list of strings, use filter() 
# to keep only strings with length greater than 4.

name = ["Shalvi", "XYZ", "Shraddha", "ABC","Mahi"]
result = list(filter(lambda x: len(x) >= 4,name))
print(result)