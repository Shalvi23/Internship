#Q16. Write a program to find common elements between two lists.

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common_elements = []
for i in list1:
    if i in list2:
        common_elements.append(i)

print(f"Common elements between the two lists are: {common_elements}")

