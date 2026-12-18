#Q14. Write a program to copy elements from one list to another using a loop.

list1 = [1, 2, 3, 4, 5]
list2 = []
for i in list1:
    list2.append(i)

print("copy of the list is: ", list2)