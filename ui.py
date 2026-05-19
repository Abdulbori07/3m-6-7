from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
)

from models import Book, Reader, Borrow
from database import SessionLocal


class LibraryWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.session = SessionLocal()

        self.setWindowTitle("Library Manager")
        self.resize(700, 600)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Book Title"))

        self.title_input = QLineEdit()
        layout.addWidget(self.title_input)

        layout.addWidget(QLabel("Author"))

        self.author_input = QLineEdit()
        layout.addWidget(self.author_input)

        self.add_book_btn = QPushButton("Add Book")
        self.add_book_btn.clicked.connect(self.add_book)
        layout.addWidget(self.add_book_btn)

        layout.addWidget(QLabel("Reader Name"))

        self.reader_input = QLineEdit()
        layout.addWidget(self.reader_input)

        self.add_reader_btn = QPushButton("Add Reader")
        self.add_reader_btn.clicked.connect(self.add_reader)
        layout.addWidget(self.add_reader_btn)

        layout.addWidget(QLabel("Search Book"))

        self.search_input = QLineEdit()
        layout.addWidget(self.search_input)

        self.search_btn = QPushButton("Search")
        self.search_btn.clicked.connect(self.search_books)
        layout.addWidget(self.search_btn)

        layout.addWidget(QLabel("Delete Book By ID"))

        self.delete_input = QLineEdit()
        layout.addWidget(self.delete_input)

        self.delete_btn = QPushButton("Delete Book")
        self.delete_btn.clicked.connect(self.delete_book)
        layout.addWidget(self.delete_btn)

        self.borrow_btn = QPushButton("Show Borrowed Books")
        self.borrow_btn.clicked.connect(self.show_borrowed_books)
        layout.addWidget(self.borrow_btn)

        self.table = QTableWidget()
        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_books()

    def load_books(self):
        books = self.session.query(Book).all()

        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Title", "Author"])
        self.table.setRowCount(len(books))

        for row, book in enumerate(books):
            self.table.setItem(row, 0, QTableWidgetItem(str(book.id)))
            self.table.setItem(row, 1, QTableWidgetItem(book.title))
            self.table.setItem(row, 2, QTableWidgetItem(book.author))

    def add_book(self):
        title = self.title_input.text()
        author = self.author_input.text()

        if not title or not author:
            QMessageBox.warning(self, "Error", "Fill all fields")
            return

        new_book = Book(title=title, author=author)

        self.session.add(new_book)
        self.session.commit()

        self.title_input.clear()
        self.author_input.clear()

        self.load_books()

    def add_reader(self):
        name = self.reader_input.text()

        if not name:
            QMessageBox.warning(self, "Error", "Enter reader name")
            return

        reader = Reader(name=name)

        self.session.add(reader)
        self.session.commit()

        self.reader_input.clear()

        QMessageBox.information(self, "Success", "Reader added")

    def search_books(self):
        text = self.search_input.text()

        books = (
            self.session.query(Book)
            .filter(Book.title.contains(text))
            .all()
        )

        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Title", "Author"])
        self.table.setRowCount(len(books))

        for row, book in enumerate(books):
            self.table.setItem(row, 0, QTableWidgetItem(str(book.id)))
            self.table.setItem(row, 1, QTableWidgetItem(book.title))
            self.table.setItem(row, 2, QTableWidgetItem(book.author))

    def delete_book(self):
        book_id = self.delete_input.text()

        if not book_id.isdigit():
            QMessageBox.warning(self, "Error", "Enter valid ID")
            return

        book = self.session.query(Book).filter_by(id=int(book_id)).first()

        if not book:
            QMessageBox.warning(self, "Error", "Book not found")
            return

        self.session.delete(book)
        self.session.commit()

        self.delete_input.clear()

        self.load_books()

    def show_borrowed_books(self):
        data = (
            self.session.query(Reader.name, Book.title)
            .join(Borrow, Reader.id == Borrow.reader_id)
            .join(Book, Book.id == Borrow.book_id)
            .all()
        )

        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Reader", "Book"])
        self.table.setRowCount(len(data))

        for row, item in enumerate(data):
            self.table.setItem(row, 0, QTableWidgetItem(item[0]))
            self.table.setItem(row, 1, QTableWidgetItem(item[1]))