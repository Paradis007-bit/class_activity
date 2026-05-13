import datetime
import json
import os


class BaseClass:
    def __init__(self, id):
        self.id = id
        self.created_at = datetime.datetime.now()
        self.updated_at = datetime.datetime.now()


class Book(BaseClass):
    def __init__(self, id, title, author, year, genre=None):
        super().__init__(id)
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isBorrowed = False


class User(BaseClass):
    def __init__(self, name, id):
        super().__init__(id)
        self.name = name

    def borrow_book(self, book):
        if not book.isBorrowed:
            book.isBorrowed = True
            book.updated_at = datetime.datetime.now()

            print(f"{self.name} borrowed '{book.title}'")

            self.save_borrow_record(book)

            return True
        else:
            print(f"'{book.title}' is already borrowed.")
            return False

    def return_book(self, book):
        if book.isBorrowed:
            book.isBorrowed = False
            book.updated_at = datetime.datetime.now()

            print(f"{self.name} returned '{book.title}'")
            return True
        else:
            print(f"'{book.title}' was not borrowed.")
            return False

    def save_borrow_record(self, book):
        record = {
            "user": {
                "id": self.id,
                "name": self.name
            },
            "book": {
                "id": book.id,
                "title": book.title,
                "author": book.author,
                "year": book.year,
                "genre": book.genre
            },
            "borrowed_at": datetime.datetime.now().isoformat()
        }

        filename = "library_data.json"

        if os.path.exists(filename):
            with open(filename, "r") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = []
        else:
            data = []


        data.append(record)

        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

        print("Borrow record saved to library_data.json")

class LibraryEncoder(json.JSONEncoder):
    """Custom encoder to handle datetime objects"""

    def default(self, obj):
        if isinstance(obj, datetime.datetime):
            return obj.isoformat()
        return super().default(obj)
class BorrowRecord:
    def __init__(self, user, book):
        self.user = user
        self.book = book
        self.borrowed_at = datetime.datetime.now()


bookone = Book(101, "The Great Gatsby", "F. Scott Fitzgerald", 1925)
booktwo = Book(102,"Atomic Habits","James Clear",2018)


userone = User("Bob", 1)
usertwo = User("Eric",2)

userone.borrow_book(bookone)
