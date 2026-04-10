from add_books import add_book
from issue_books import issue_book
from show_books import show_book
from return_books import returng_book



def library():
    while True:
        print("\n1.add books")
        print("\n1.issue books")
        print("\n1.show books")
        print("\n1.return books")
        print("\n1.utils books")
        print("\n1.exit")
        choice = int(input("enter your choice:"))
        if choice.isdigit():
            choice = int(choice)
            if choice == 1: add_book()
            elif choice == 2: issue_book()
            elif choice == 3: show_book()
            elif choice == 4: return_book()
            elif choice == 5: 
                print("Thank you")
                break
            else:
                print("invalid output!!!")