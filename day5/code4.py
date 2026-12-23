#4. Unique Student Attendance 
#• Create two sets representing students attending classes on 
#Monday and Tuesday. 
#• Find students who attended both days. 
#• Find students who attended only Monday. 
#• Find students who attended only Tuesday.

set_monday = {"Shalvi", "Shraddha", "Radha"}
set_tuesday= {"Anny", "Shahin","Neha","Shalvi"}

both_days = set_monday & set_tuesday
only_Monday = set_monday - set_tuesday
only_Tuesday = set_tuesday - set_monday

print("Both Days: ", both_days)
print("only monday: ", only_Monday)
print("only Tuesday: ", only_Tuesday)






