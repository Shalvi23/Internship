#Q6 .Given two lists of numbers, use map() 
# to create a new list containing the sum of corresponding elements.

num1 = [1,2,3,4]
num2 = [5,6,7,8]

result = list(map(lambda x,y: x + y, num1,num2))
print(result)