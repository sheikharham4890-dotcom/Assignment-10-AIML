class Book:
    def __init__(self, tittle, author, price ):
        self.tittle = tittle
        self.author =author
        self.price = price


    def show_details(self):
        print("Tittle:", self.tittle)
        print("Author:", self.author)
        print("Price:", self.price)
        print()

book1 = Book("Java", "Anant Rathi", 699)
book2 = Book("C++", "Alice", 599)

book1.show_details()
book2.show_details()
