#1. Student Information 
#• Create a dictionary containing a student's name, age, roll 
#number, and marks. 
#• Display all the details. 
#• Update the student's marks. 
#• Add a new key called grade.

dict_student = {
    "name" : "Shalvi",
    "age" : 21,
    "roll_number" : 100935,
    "marks" : 85
}
print("Student Details:")
for key, value in dict_student.items():
    print(f"{key}: {value}")

dict_student["marks"] = 90
dict_student["grade"] = "A"

print("\nUpdated Student Details:")
for key, value in dict_student.items():
    print(f"{key}: {value}")


