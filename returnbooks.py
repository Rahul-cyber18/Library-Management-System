from utils import books
from utils import issued_books
# return books
def returnbooks():
    name=input("Enter book name:")
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print("Book returned and is available for reissuing")
    else:
        print("Book not returned yet")