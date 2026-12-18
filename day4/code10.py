#Q10. Write a program to count the frequency of a given element in a list.

list = [1,2,3,4,5,1,2,1]
element = int(input("Enter an element to count its frequency: "))
frequency = 0
for i in list:
    if i == element:
        frequency += 1
print(f"Frequency of {element} in the list is: {frequency}")