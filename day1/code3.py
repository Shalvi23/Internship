n = int(input("Enter 4 digit number: "))
a = n//1000
b = (n//100)%10
c = (n//10)%10
d = n%10
print(a, b, c, d)
print(a*1000, "+", b*100, "+", c*10, "+", d)
print(d*1000+c*100+b*10+a)