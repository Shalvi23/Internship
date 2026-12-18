#Q8. Write a program to count positive and negative numbers in a list.

list = [23,25,-45,-12,0]
pos_count = 0
neg_count = 0
for i in list:
    if i >= 0:
        pos_count += 1
    elif i < 0:
        neg_count += 1

print("positive numbers in list is", pos_count)
print("negative numbers in list is", neg_count)



