#Q1. Write a function show_details() that accepts name, age, and city as arguments. 
#Display all details. 
#If age is less than 18, print "Minor". 
#If age is between 18 and 59, print "Adult". 
#If age is 60 or above, print "Senior Citizen". 
#Convert the city name to uppercase before displaying it.

def show_details(name,age,city):

    if age < 18:
        print("Minor")
    elif 18 <= age < 59:
        print("Adult")
    elif age >= 60:
        print("Senior Citizen")

    print(f"city : {city.upper()}")

show_details("Shalvi", 21, "ich")