#Q2. Write a function that takes a number as input and returns whether the number is even or
#odd

def fun(num):
    if num % 2 == 0:
        print(f"{num} is even Number")
    else:
        print(f"{num} is odd Number")
    return num

num = int(input("Enter the Number: "))
fun(num)