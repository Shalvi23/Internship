#3. Student Marks Management System 
#• Store student names and their marks in a dictionary. 
#• Add new students. 
#• Search for a student. 
#• Update marks. 
#• Delete a student. 
#• Display the topper. 

dict_students = {
    "Shalvi": 95,
    "Shraddha": 90,
    "Radha": 87
}
def add_student(name, marks):   
    dict_students[name] = marks
    print(f"Added {name} with marks {marks}.")

def search_student(name):
    if name in dict_students:
        print(f"{name} has marks: {dict_students[name]}")
    else:
        print(f"{name} not found.")

def update_marks(name, marks):
    if name in dict_students:
        dict_students[name] = marks
        print(f"Updated {name}'s marks to {marks}.")
    else:
        print(f"{name} not found.")

def delete_student(name):
    if name in dict_students:
        del dict_students[name]
        print(f"Deleted {name} from records.")
    else:
        print(f"{name} not found.")

def display_topper():
    if dict_students:
        topper = max(dict_students, key = dict_students.get)
        print(f"The topper is {topper} with marks {dict_students[topper]}.")
    else:
        print("No students in the record.")

while True:
    print("\nStudent Marks Management System")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Display Topper")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        add_student(name, marks)
    elif choice == '2':
        name = input("Enter student name to search: ")
        search_student(name)
    elif choice == '3':
        name = input("Enter student name to update marks: ")
        marks = int(input("Enter new marks: "))
        update_marks(name, marks)
    elif choice == '4':
        name = input("Enter student name to delete: ")
        delete_student(name)
    elif choice == '5':
        display_topper()
    elif choice == '6':
        break
    else:
        print("Invalid choice. Please try again.")  

