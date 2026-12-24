#Q19.From a list of strings, use filter()to select strings longer than 3 characters, then use map()to convert them to uppercase.
 
names = ["shalvi", "Shraddha" ,"AB", "YZ"]
result = list(map(str.upper,
filter(lambda x: len(x) > 3, names)))
print(result)

