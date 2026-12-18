#Q17. Write a program to merge two lists into a single list.

list1 = [1, 2, 3]
list2 = [4, 5, 6]
merged_list = []
for i in list1:
    merged_list.append(i)

for i in list2:
    merged_list.append(i)

print(f"Merged list is: {merged_list}")