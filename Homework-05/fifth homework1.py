library={"1":{"title":"mokafat","author":"dastayofski"},
          "2":{"title":"a","author":"b"},
         "3":{"title":"c","author":"d"}}
borrowed_books={}
while True:
    print("Enter your choice:\n 1.add\n 2.borrow \n 3.delete\n 4.give back \n 5.show books\n 6.search \n 7.exit")
    choice = input ("Enter your choice: ")
    if choice == "1":
        book_id = input("Enter book id: ")
        if book_id in library.keys():
            print("this id has been already existed")
        else:
            bookname= input("Enter book name: ")
            bookauthor = input("Enter book author: ")
            library.update({book_id:{"title":bookname, "author":bookauthor}})
            #library[book_id] = {"title" : bookname, "author": bookauthor}
            print(f" {bookname} book with id {book_id} has been added successfully.")
    elif choice == "2":
        bookname = input("Enter book name: ")
        for key in library:
            if library[key]["title"] == bookname:
                borrowed_books[key]=library.pop(key)
                print("book borrowed successfully")
                break
        else:
                print("this book has already been borrowed!")
    elif choice == "3":
        bookname = input("Enter book name: ")
        for key in library:
            if library[key]["title"] == bookname:
                library.pop(key)
                print("book delete successfully")
                break
        else:
            print("this book does not exist")
    elif choice == "4":
        bookname = input("Enter book name: ")
        for key in borrowed_books:
            if borrowed_books[key]["title"] == bookname:
                library.update({key:borrowed_books.pop(key)})
                print("book returned successfully")
                break
        else:
            print("this book was not borrowed")

    elif choice == "5":
        # print(library.items())
        # print()
        #مرتب تر:
        # for key, value in library.items():
        #     print(key)
        #     print(value)
        #     print()
        print("library books:")
        for k,v in library.items():
            print("---------------------------")
            print("book id: ",k)
            print("book title: ",v["title"])
            print("book author: ",v["author"])
            print("----------------------------")
            print()
    elif choice == "6":
        user_book_name = input("Enter book name: ")
        for k,v in library.items():
            if user_book_name == v["title"]:
                print(f"the {user_book_name} book with id {k} exists")
                break
        else:
                print(f"the {user_book_name} book does not exist")
    elif choice == "7":
        break
    else:
        print("Please enter a valid choice")


    print()