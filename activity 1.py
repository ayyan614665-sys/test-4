class Book:
    def __init__(self,title, author):
        self.title = title
        self.author= author
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print("You have borrowed: ",self.title)
        else: 
            print("The book is already borrowed to someone else")

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(self.title, "Has been returned")
        else:
            print("This book has not been borrowed")


book_1 = Book("Harry potter", "J.K Rowelling")
book_2 = Book("1984","George Orwell")
book_3 = Book("To Kill a Mockingbird", "Harper Lee")

book_1.borrow()
book_2.borrow()
book_1.borrow()

book_1.return_book()
book_3.return_book()


        
            
        