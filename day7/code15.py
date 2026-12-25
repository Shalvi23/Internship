#Q15.Create a class Teacher with name.
#Create a class Coursethat is associated with a Teacher.
#Display course and teacher details

class Teacher:
    def __init__(self,name):
        self.name = name

class Course:
    def __init__(self,course_name,teacher):
        self.course_name = course_name
        self.teacher = teacher

    def display(self):
        print("course: ", self.course_name)
        print("Teacher: ",self.teacher.name)

t = Teacher("Shalvi")
c = Course("Python", t)
c.display()