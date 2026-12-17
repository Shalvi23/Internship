#Q6. Write a function that takes a number and returns:
#"Positive"
#if the number is positive
#"Negative"
# if the number is negative
#"Zero"
# if the number is zero

def check_number(num):
    if num  > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

num = int(input("Enter the Number:"))
result = check_number(num)
print(f"{num} is {result}")
