class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.status = "Available"

    def issue_book(self):
        if self.status == "Available":
            self.status = "Issued"
            print("Book issued successfully.")
        else:
            print("Book is already issued.")

    def return_book(self):
        if self.status == "Issued":
            self.status = "Available"
            print("Book returned successfully.")
        else:
            print("Book is already available.")

    def show_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Status:", self.status)
        print()

books = []

while True:
    print("\n1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Show All Books")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter title: ")
        author = input("Enter author: ")
        books.append(Book(title, author))
        print("Book added successfully.")

    elif choice == "2":
        title = input("Enter book title : ")
        for book in books:
            if book.title == title:
                book.issue_book()
                found = True
                break
        

    elif choice == "3":
        title = input("Enter book title: ")
        for book in books:
            if book.title == title:
                book.return_book()
                break
        

    elif choice == "4":
         for book in books:
                book.show_info()

    elif choice == "5":
        print("Exiting The Program.")
        break

    else:
        print("Invalid choice. Please try again.")