#Q11.Use filter() to create a list of even numbers from a given list.

even = [1,2,3,4,5,6,7,8,9,10]
result = list(filter(lambda n: n%2==0, even))
print(result)