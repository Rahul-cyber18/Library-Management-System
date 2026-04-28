from utils import books
# show books
def showbooks():
    if len(books)==0:
        print("Book not available")
    else:
        print("Book is available")
        for book in books:
            print("-", book)