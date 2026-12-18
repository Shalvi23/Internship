#Q5. Write a program to find the smallest element in a list without using 
#min()

list = [5,2,8,3,9]
smallest = list[0]
for i in list: 
    if i < smallest:
        smallest = i
print("smallest element is : ",smallest)
