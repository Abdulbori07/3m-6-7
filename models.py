from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)

    borrows = relationship("Borrow", back_populates="book")


class Reader(Base):
    __tablename__ = "readers"

    id = Column(Integer, primary_key=True)
    name = Column(String)

    borrows = relationship("Borrow", back_populates="reader")


class Borrow(Base):
    __tablename__ = "borrows"

    id = Column(Integer, primary_key=True)

    reader_id = Column(Integer, ForeignKey("readers.id"))
    book_id = Column(Integer, ForeignKey("books.id"))

    reader = relationship("Reader", back_populates="borrows")
    book = relationship("Book", back_populates="borrows")