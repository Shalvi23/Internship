#Q8. Write a function that takes marks as input and returns the grade:
#A
#B
#C
#for marks >= 90
#for marks >= 75
#for marks >= 50
#F
#otherwise

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

marks = int(input("Enter the Marks: "))
grade = calculate_grade(marks)
print(f"Grade for marks {marks} = {grade}")



