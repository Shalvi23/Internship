#Q1.Given a list of integers, use map() to create a new list containing the square of each number

numbers = list(map(int,input("Enter numbers: " ).split()))

squares = list(map(lambda x: x*x, numbers))

print("Original List: ",numbers)
print("square List: ", squares)

