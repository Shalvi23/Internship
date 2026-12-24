#Q10.Given a list of prices, 
# use map() to apply a 10% discount to each price.

numbers = [120,201,321,799,383]
result = list(map(lambda x: x-(x*10/100),numbers))
print(result)