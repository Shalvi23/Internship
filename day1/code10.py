m1 = int(input("Enter a marks: "))
m2 = int(input("Enter b marks: "))
m3 = int(input("Enter c marks: "))
marks = (m1 + m2 + m3) / 3
print("The average marks is:", marks)
if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:   
    print("Grade D")
else:
    print("Grade F")
