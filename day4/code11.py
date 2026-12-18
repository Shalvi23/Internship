#Q11. Write a program to create a new list containing only even numbers from an existing list.

def even_numbers_from_list():
    list = [1,2,3,4,5,6,7,8,9,10]
    even_numbers = []
    for i in list:
        if i % 2 == 0:
            even_numbers.append(i)
    return even_numbers

print(f"list of even numbers: {even_numbers_from_list()}")

