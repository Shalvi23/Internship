#Q4. Write a program to find the largest element in a list without using 
#max()


list = [11,53,23,77,44]
largest = list[0]
for i in list:
    if i > largest:
        largest = i
print(f"largest element in the list is: ", largest)