#Q3Write a function student_result(name, marks) that accepts student name and marks and 
#prints whether the student has passed. Consider marks ≥ 40 as passing. 

def student_result(name, marks):
    if marks >= 40:
        print(f"{name} has passed the exam.")
    else:
        print(f"{name} has failed the exam.")

student_name = input("Enter the student name: ")
student_marks = int(input("Enter the student marks: ")) 
student_result(student_name, student_marks)