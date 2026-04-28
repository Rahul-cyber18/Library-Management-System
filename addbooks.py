from utils import books
#add books
def addbooks():
    print("Adding books:")
    name=input("Enter book name: ")
    books.append(name)
    print("Book added successfully:")