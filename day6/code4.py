#Q4.Given a list of temperatures in Celsius, use map() 
#to convert them to Fahrenheit
#Formula: F = (C × 9/5) + 32

numbers = [1,2,3,4,5,6,7,8,9,10]
result = list(map(lambda c: (c * 9/5) + 32, numbers))
print(result)
