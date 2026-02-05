class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_book_details(self):
        print("Title:", self.title)
        print("Author:", self.author)


class Member:
    def __init__(self, issued_to, issued_date):
        self.issued_to = issued_to
        self.issued_date = issued_date

    def display_member_details(self):
        print("Issued To:", self.issued_to)
        print("Issued Date:", self.issued_date)


class IssuedBook(Book, Member):
    def __init__(self, title, author, issued_to, issued_date):
        Book.__init__(self, title, author)
        Member.__init__(self, issued_to, issued_date)

    def display_all_details(self):
        self.display_book_details()
        self.display_member_details()


obj = IssuedBook(
    "Python Programming",
    "Guido van Rossum",
    "Ruchitha",
    "02-02-2026"
)

obj.display_all_details()