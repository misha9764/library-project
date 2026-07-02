from aiohttp import base_protocol


class Book:
    def __init__(self,title,autor,year):
        self.title=title
        self.autor=autor
        self.year=year
    def __str__(self):
        return f'Название: {self.title}, Автор: {self.autor}, Год: {self.year}'

class Library:
    def __init__(self):
        self.books=[]

    def add_book(self,book):
        self.books.append(book)

    def list_books(self):
        for i in self.books:
            print(i)

    def remove_book(self,title):
        for book in self.books:
            if book.title==title:
                self.books.remove(book)
                print(f"Книга '{title}' удалена.")
                return
        print(f"Книга '{title}' не найдена.")

    def find_by_author(self,autor):
        k=0
        for book in self.books:
            if book.autor==autor:
                print(book)
                k+=1
        if k==0:
            print('Такого автора нет')

    def total_books(self):
        return len(self.books)

    def find_by_year(self,year):
        k=0
        for book in self.books:
            if book.year==year:
                print(book)
                k+=1
        if k==0:
            print('такого года нет')

    def get_books_by_author(self,autor):
        return [book for book in self.books if book.autor == autor]

    def get_books_by_year(self,year):
        return [book for book in self.books if book.year == year]

    def get_book_by_title(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def get_all_books(self):
        return self.books

    def get_books_by_title_contains(self, phrase):
        return [book for book in self.books if phrase in book.title.lower() ]

    def get_books_by_author_contains(self,phrase):
        return [book for book in self.books if phrase in book.autor.lower()]

# Создаем книги
book1 = Book("Война и мир", "Толстой", 1869)
book2 = Book("Преступление и наказание", "Достоевский", 1866)
book3 = Book("Мастер и Маргарита", "Булгаков", 1967)

# Создаем библиотеку
lib = Library()

# Добавляем книги
lib.add_book(book1)
lib.add_book(book2)
lib.add_book(book3)

# Выводим список
# lib.list_books()

# lib.find_by_year(189)

# print(lib.get_books_by_author('Толстой'))

# tolstoy_books = lib.get_books_by_author("Толстой")
# for book in tolstoy_books:
#     print(book)
books = lib.get_books_by_author_contains("то")
for book in books:
    print(book)  # Война и мир (Толстой) и Преступление и наказание (Достоевский)