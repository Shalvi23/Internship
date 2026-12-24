#Q16.Use filter() to remove empty strings from a list

names = ["Shalvi", "", "Shradhii", "","Anny"]
result = list(filter(None, names))
print(result)