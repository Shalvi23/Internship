#Q4. Write a function that takes the length and width of a rectangle and returns its area

def area(Length, width):
    area = Length * width
    return area

Length = int(input("Enter the Length of Rectangle: "))
width = int(input("Enter the Width of Rectangle: "))
area = area(Length, width)
print(f"Area of Rectangle = {area}")