#Q1. Write a function that takes two numbers as parameters and returns their sum.
def add_numbers(num1, num2):
    return num1 + num2

num1 = int(input("Enter the First Number: "))
num2 = int(input("Enter the Second Number: "))
sum_result = add_numbers(num1, num2)
print(f"Sum of {num1} and {num2} = {sum_result}")