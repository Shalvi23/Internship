#Q2.Given a list of integers, use map() to create a new list containing the cube of each number.

numbers = list(map(int, input("Enter numbers: ").split()))
cube = list(map(lambda x: x**3,numbers))

print("Original list: ",numbers)
print("Cubed list: ",cube)





