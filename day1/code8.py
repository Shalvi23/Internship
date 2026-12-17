n = int(input("Enter number of calls: "))
if n <= 100:
    bill = 200
elif n <= 150:
    bill = 200 + (n-100)*0.60
elif n <= 200:
    bill = 230 + (n-150)*0.50
else:
    bill = 255 + (n-200)*0.40
print("Telephone bill =", bill)