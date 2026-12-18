#Q9. Write a program to check whether a given number exists in a list.
list = [1,2,3,4,5]
num = int(input("Enter a number to check: "))
found = False
for i in list:
    if i == num:
        found = True
        break
if found:
    print(f"{num} exists in the list.")
else:
    print(f"{num} does not exist in the list.") 
