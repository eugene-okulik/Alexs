class Book:
    material = 'бумага'
    has_text = True

    def __init__(self, title, author, count_pages, isbn):
        self.title = title
        self.author = author
        self.count_pages = count_pages
        self.isbn = isbn
        self.is_reserved = False

    def reserved(self):
        self.is_reserved = True

    def print_book(self):
        if self.is_reserved == False:
            print(
                f'Название: {self.title}, Автор: {self.author}, страниц: {self.count_pages},  '
                f'материал: {Book.material}'
            )
        else:
            print(
                f'Название: {self.title}, Автор: {self.author}, страниц: {self.count_pages},  '
                f'материал: {Book.material}, зарезервирована'
            )

book1 = Book(title = "Идиот", author = "Достоевский", count_pages = 330, isbn = "123456")
book2 = Book(title = "Мертвые души", author = "Гоголь", count_pages = 350, isbn = "134567")
book3 = Book(title = "Мцыри", author = "Лермонтов", count_pages = 290, isbn = "134456")
book4 = Book(title = "Капитанская дочка", author = "Пушкин", count_pages = 310, isbn = "134599")
book5 = Book(title = "Евгений Онегин", author = "Пушкин", count_pages = 280, isbn = "176599")

book1.print_book()
book2.print_book()
book3.print_book()
book4.reserved()
book4.print_book()
book5.print_book()


class SchoolBook(Book):
    def __init__(self, title, author, count_pages, isbn, subject, school_class, has_task):
        Book.__init__(self, title, author, count_pages, isbn)
        self.subject = subject
        self.school_class = school_class
        self.has_task = has_task

    def print_school_book(self):
        if self.is_reserved == False:
            print(
                f'Название: {self.title}, Автор: {self.author}, страниц: {self.count_pages},  '
                f'предмет: {self.subject}, класс: {self.school_class}'
            )
        else:
            print(
                f'Название: {self.title}, Автор: {self.author}, страниц: {self.count_pages},  '
                f'предмет: {self.subject}, класс: {self.school_class}, зарезервирована'
            )

school_book1 = SchoolBook(
    title = 'Алгебра', author = 'Иванов', count_pages = '200', isbn = '123678', subject = 'Математика',
    school_class = 9, has_task = True
)
school_book2 = SchoolBook(
    title = 'Геометрия', author = 'Петров', count_pages = '220', isbn = '120943', subject = 'Математика',
    school_class = 8, has_task = True
)
school_book3 = SchoolBook(
    title = 'Тригонометрия', author = 'Сидоров', count_pages = '190', isbn = '125943', subject = 'Математика',
    school_class = 10, has_task = True
)

school_book1.print_school_book()
school_book2.reserved()
school_book2.print_school_book()
school_book3.print_school_book()
