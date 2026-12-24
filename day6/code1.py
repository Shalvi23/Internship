#Q1.Use map() to create a new list containing the 
#square of each number from a given list.

numbers = [1,2,3,4,5,6,7,8,9,10]
squared_numbers = list(map(lambda i: i**2, numbers))
print(squared_numbers)