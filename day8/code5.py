#Q5.Given a list of integers, use map() to convert all numbers into strings.

numbers = list(map(int,input("Enter numbers: ")))
result = list(map(str, numbers))
print(result)
