#Q8.Given two lists of equal length, use map() to create a new list containing the sum of corresponding
#elements

list1 = list(map(int, input("Enter numbers of list1: ").split()))
list2 = list(map(int, input("Enter numbers of list2: ").split()))

result = []

for i in range(len(list1)):
    result.append(list1[i] + list2[i])

print("Sum of two lists: ", result)