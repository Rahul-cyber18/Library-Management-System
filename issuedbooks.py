from utils import books
from utils import issued_books
from showbooks import showbooks
#issue books
def issuebooks():
    showbooks()
    name=input("enter name of the book:")
    if name in books:
        books.remove(name)
        issued_books.append(name)
        print("book issued")
    else:
        print("no book issued")