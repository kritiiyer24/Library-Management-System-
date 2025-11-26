# Write a program to create a menu-driven Library 
# Management System that can do these four tasks - 
# display a book, lend or return a book and add a book. 
# Make use of OOPs concepts, loops and conditional 
# statements wherever required.

class Library:
    def __init__(self,book1,book2,book3,book4):
        self.book1=book1
        self.book2=book2
        self.book3=book3
        self.book4=book4
    def displayBook(self): 
        print("We have four books in library:", self.book1, self.book2, self.book3, self.book4) 
    def lendBook(self):
        print("Which book would you like to lend?: ", self.book1, self.book2, self.book3, self.book4)
    def returnBook(self):
        print("Which book would you like to return?: ", self.book1, self.book2, self.book3, self.book4)

a=Library("1","2","3","4")
a.displayBook()
a.lendBook()
a.returnBook()