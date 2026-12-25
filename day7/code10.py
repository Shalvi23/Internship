#Q10.Create a class Book with title and author.
#Add a method to display book details.

class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author

    def display(self):
        print("title: ",self.title)
        print("author: ",self.author)

b1 = Book("Python", "ABC")
b1.display()
        