#Q13. Write a program to reverse a list without using slicing or 
#reverse()

list = [1,2,3,4,5]
reversed_list = []
for i in range(len(list)-1, -1, -1):
    reversed_list.append(list[i])

print(f"Reversed list is: {reversed_list}")

#Q14. Write a program to copy elements from one list to another using a loop.

list1 = [1, 2, 3, 4, 5]
list2 = []
for i in list1:
    list2.append(i)

print("copy of the list is: ", list2)


