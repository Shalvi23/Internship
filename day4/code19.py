#Q19. Write a program to check whether a list is sorted in ascending order.

list = [1, 2, 3, 4, 5]
is_sorted = True
for i in range(len(list) - 1):
    if list[i] > list[i + 1]:
        is_sorted = False
        break
if is_sorted:
    print("The list is sorted in ascending order.")
else:
    print("The list is not sorted in ascending order.")