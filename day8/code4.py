numbers= list(map(int,input("Enter numbers: ").split()))
result = list(map(lambda p: int(p*1.10),numbers))

print(result)