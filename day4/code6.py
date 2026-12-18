#Q6. Write a program to count how many even numbers are present in a list

list = [2,5,6,8,1]
count = 0 
for i in list:
    if i % 2 == 0:
        count += 1
print(f"Number of even numbers in list : {count}")
