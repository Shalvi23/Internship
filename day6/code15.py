#Q15.Use filter() to extract positive numbers from a list.

numbers = [10,0,-34,22,-3,11,-4]
result = list(filter(lambda x: x>0 , numbers))
print(result)