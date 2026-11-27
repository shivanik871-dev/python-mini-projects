import json
import os

FILE = "books.json"

class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available

    def to_dict(self):
        return {"title": self.title, "author": self.author, "isbn": self.isbn, "available": self.available}

class Library:
    def __init__(self):
        self.books = self.load()

    def load(self):
        if os.path.exists(FILE):
            with open(FILE) as f:
                return [Book(**d) for d in json.load(f)]
        return []

    def save(self):
        with open(FILE, "w") as f:
            json.dump([b.to_dict() for b in self.books], f, indent=2)

    def add_book(self):
        isbn = input("ISBN: ").strip()
        if any(b.isbn == isbn for b in self.books):
            print("Book already exists!")
            return
        title = input("Title: ")
        author = input("Author: ")
        self.books.append(Book(title, author, isbn))
        self.save()
        print("Book added!")

    def search(self):
        query = input("Search by title/author/ISBN: ").lower()
        found = [b for b in self.books if query in b.title.lower() or query in b.author.lower() or query in b.isbn.lower()]
        if not found:
            print("No books found.")
        for b in found:
            status = "Available" if b.available else "Borrowed"
            print(f"{b.title} by {b.author} | ISBN: {b.isbn} | {status}")

    def borrow_return(self, borrow=True):
        isbn = input("Enter ISBN: ")
        for b in self.books:
            if b.isbn == isbn:
                if borrow and not b.available:
                    print("Already borrowed!")
                    return
                if not borrow and b.available:
                    print("Already in library!")
                    return
                b.available = not borrow
                self.save()
                print("Borrowed!" if borrow else "Returned!")
                return
        print("Book not found.")

    def view_all(self):
        if not self.books:
            print("Library is empty.")
            return
        for b in self.books:
            status = "Available" if b.available else "Borrowed"
            print(f"{b.title} | {b.author} | {b.isbn} | {status}")

def main():
    lib = Library()
    while True:
        print("\n1. Add  2. Search  3. Borrow  4. Return  5. View All  6. Exit")
        c = input("Choose: ")
        if c == "1": lib.add_book()
        elif c == "2": lib.search()
        elif c == "3": lib.borrow_return(True)
        elif c == "4": lib.borrow_return(False)
        elif c == "5": lib.view_all()
        elif c == "6": break

if __name__ == "__main__":
    main()