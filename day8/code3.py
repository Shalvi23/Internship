#Q3.Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.
#Formula: F = (C × 9/5) + 32

numbers = list(map(int, input("Enter Numbers: ").split()))
celsius = list(map(lambda c: (c*9/5)+32, numbers))

print("Original list: ",numbers)
print("convert into Fahrenheit: ",celsius)