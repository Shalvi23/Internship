#Q20. Write a program to find the second largest element in a list
list = [11, 53, 23, 77, 44]
if len(list) < 2:
    print("List must contain at least two elements.")
else:
    largest = second_largest = float('-inf')
    for i in list:
        if i > largest:
            second_largest = largest
            largest = i
        elif largest > i > second_largest:
            second_largest = i

    if second_largest == float('-inf'):
        print("There is no second largest element.")
    else:
        print(f"The second largest element in the list is: {second_largest}")