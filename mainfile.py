from addbooks import addbooks
from showbooks import showbooks
from issuedbooks import issuebooks
from returnbooks import returnbooks
# main body
def library():
    while True:
        print("\n1. add books")
        print("2. show books")
        print("3. issue books")
        print("4. return books")
        print("5. exit")

        choice=int(input("Enter your choice:"))
        if choice==1:
            addbooks()
        elif choice==2:
            showbooks()
        elif choice==3:
            issuebooks()
        elif choice==4:
            returnbooks()
        elif choice==5:
            print("Thank You")
            break
        else:
            print("Invalid choice")
library()
        