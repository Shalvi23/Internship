#Q18. Write a program to remove duplicate elements from a list.

list = [1, 2, 3, 4, 5, 2, 6, 2]
unique_list = []
for i in list:
    if i not in unique_list:
        unique_list.append(i)

print(f"List after removing duplicates: {unique_list}")