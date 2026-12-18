#Q15. Write a program to remove all occurrences of a given element from a list.

list = [1, 2, 3, 4, 5, 2, 6, 2]
element = int(input("Enter an element to remove from the list: "))

while element in list:
    list.remove(element)
print(f"List after removing all occurrences of {element}: {list}")

